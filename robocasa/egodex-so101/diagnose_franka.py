"""Compare paired policy executions, source-hand evidence and independent controls."""

import argparse
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
from evaluate_franka import Trial, scene


def hand_evidence(path, ir):
    frame = next(a["frames"][0] for a in ir["actions"] if a["op"] == "grasp")
    with h5py.File(path) as demo:
        names = [ir["hand"] + tip for tip in ("ThumbTip", "IndexFingerTip")]
        selection = slice(max(0, frame - 2), frame + 3)
        thumb, index = [demo["transforms"][n][selection, :3, 3] for n in names]
        confidence = np.minimum(*(demo["confidences"][n][selection] for n in names))
        separation = np.linalg.norm(thumb - index, axis=1)
        good = np.isfinite(separation) & (confidence >= 0.2)
        return dict(
            inferred_grasp_frame=frame,
            reliable_pairs=int(good.sum()),
            median_tip_separation_m=float(np.median(separation[good]))
            if good.any()
            else None,
            hdf5_groups=sorted(demo.keys()),
        )


def world_points(depth, selection, intrinsics, pose):
    v, u = np.where(selection & (depth > 0))
    pixels = np.column_stack((u, v, np.ones_like(u)))
    camera_xyz = (pixels @ np.linalg.inv(intrinsics).T) * depth[v, u, None]
    return camera_xyz @ pose[:3, :3].T + pose[:3, 3]


def rectangle_clearance(xy, lo, hi):
    """Signed clearance to the nearest of the four rectangular bounds."""
    return float(np.min(np.minimum(xy.min(axis=0) - lo, hi - xy.max(axis=0))))


def inspect_edge(trial):
    # Independent experiment on trials where settled physical success and the policy disagree.
    # The pre-placement depth mask is acquired before the post-release item can occlude the support.
    layout = trial.layout
    target = trial.ir["destination"]
    plane, _, _ = trial.get_object_pose("inside floor of the " + target, True)
    pitch = 0.0005
    extent = layout["width"] + 0.012
    views = [(0.0, 0.0), (0.45, 0.0), (-0.45, 0.0), (0.0, 0.45), (0.0, -0.45)]
    support_points = []
    for offset in views:
        depth, hit, K, pose = trial.capture_depth(plane, extent, pitch, offset)
        support_points.append(world_points(depth, hit == trial.support, K, pose))
    support = np.concatenate(support_points)[:, :2]
    trial.run()
    observations = []
    for offset in views:
        depth, hit, K, pose = trial.capture_depth(plane, extent, pitch, offset)
        observed = (hit >= 0) & (trial.m.geom_bodyid[np.maximum(hit, 0)] == trial.item)
        observations.append(world_points(depth, observed, K, pose))
    points = np.concatenate(observations)
    center, rot = trial.item_pose()
    half = (np.abs(rot) @ layout["half"])[:2]
    goal, width = layout["goal"], layout["width"]
    item_clearance = None
    if len(points):
        item_clearance = rectangle_clearance(
            points[:, :2], support.min(axis=0), support.max(axis=0)
        )
    return dict(
        sensor_pitch_m=pitch,
        visible_item_pixels=len(points),
        camera_offsets_xy_m=views,
        visible_item_pixels_per_view=[len(arr) for arr in observations],
        visible_item_to_visible_support_bbox_m=item_clearance,
        oracle_mesh_clearance_m=rectangle_clearance(
            trial.item_vertices()[:, :2], goal - width, goal + width
        ),
        enclosing_box_clearance_m=rectangle_clearance(
            np.stack((center[:2] - half, center[:2] + half)), goal - width, goal + width
        ),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("runs", "model", "assets", "demos", "out"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--seeds", nargs="+", default=list(range(8)), type=int)
    args = parser.parse_args()
    modes = ["old-original", "new-original", "old-fixed", "new-fixed"]
    report = dict(
        seeds=args.seeds,
        original_seeds=[0, 1, 2],
        controls={},
        runs={},
        remaining_disagreements=[],
    )
    for folder in sorted(path for path in args.assets.iterdir() if path.is_dir()):
        clip = folder.name
        ir = json.loads((folder / f"policy_{clip}.ir.json").read_text())
        source = (folder / f"policy_{clip}.py").read_bytes()
        report["runs"][clip] = {}
        report["controls"][clip] = dict(
            source=hand_evidence(args.demos / f"{clip}.hdf5", ir), parked={}
        )
        for mode in modes:
            rows = []
            for seed in args.seeds:
                run = json.loads(
                    (args.runs / mode / clip / f"trial-{seed}.json").read_text()
                )
                result, samples = run["result"], run["samples"]
                if (
                    mode.startswith("new")
                    and result["policy_sha256"] != hashlib.sha256(source).hexdigest()
                ):
                    raise ValueError(
                        "Executed prediction differs from the requested program."
                    )
                if result["multicontact"] != mode.endswith("fixed"):
                    raise ValueError(
                        "Contact configuration differs from the requested comparison."
                    )
                close = next(
                    c["t"] for c in run["commands"] if c["api"] == "close_gripper"
                )
                sample = max(
                    (s for s in samples if s["t"] <= close), key=lambda s: s["t"]
                )
                offset = (
                    np.array(sample["object_xyz"][:2])
                    - result["initial_object_xyz"][:2]
                )
                rows.append(
                    {**result, "preclose_xy_drift_m": float(np.linalg.norm(offset))}
                )
                if mode == "new-fixed" and result["placed"] and not result["completed"]:
                    model, layout = scene(args.model, ir, seed)
                    if not layout["plate"]:
                        edge = inspect_edge(Trial(model, layout, ir, source.decode()))
                        report["remaining_disagreements"].append(
                            dict(clip=clip, seed=seed, **edge)
                        )
            report["runs"][clip][mode] = rows
        for enabled in (False, True):
            drifts = []
            for seed in args.seeds:
                model, layout = scene(args.model, ir, seed, multicontact=enabled)
                trial = Trial(model, layout, ir, "")
                initial = trial.item_pose()[0].copy()
                trial.advance(round(2 / model.opt.timestep))
                drifts.append(
                    float(np.linalg.norm((trial.item_pose()[0] - initial)[:2]))
                )
            report["controls"][clip]["parked"]["multi" if enabled else "original"] = (
                drifts
            )
    args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
