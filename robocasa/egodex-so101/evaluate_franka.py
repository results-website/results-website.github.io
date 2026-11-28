"""Execute frozen CaP-X programs on a dynamic Panda and score measured object outcomes.

Usage: MUJOCO_GL=egl python evaluate_franka.py --model /path/to/panda_scene.xml
       --assets gallery/assets --output /tmp/executions --seeds 0 1 2 --video
The evaluation adapter uses oracle scene geometry and a top-down grasp proposal.
"""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

import mujoco as mj
import numpy as np
from scipy.spatial.transform import Rotation

from support_depth import support_from_depth

DT = 0.002
TABLE = 0.13
HOME = np.array([0.0, -0.40, 0.0, -2.2, 0.0, 1.85, 0.7854])
DOWN = np.array([0.0, 1.0, 0.0, 0.0])
FPS = 25


def vec(a):
    return " ".join(str(float(v)) for v in a)


def ring(parent, radius, height, color, count=16, density=350):
    for k in range(count):
        angle = k * 2 * np.pi / count
        ET.SubElement(
            parent,
            "geom",
            type="box",
            rgba=color,
            density=str(density),
            size=vec([0.0025, radius * np.tan(np.pi / count), height / 2]),
            pos=vec([radius * np.cos(angle), radius * np.sin(angle), height / 2]),
            euler=vec([0, 0, angle]),
        )


def scene(model_path, ir, seed, multicontact=True):
    rng = np.random.default_rng(seed)
    pos = np.array([0.43, -0.13]) + rng.uniform(-0.025, 0.025, 2)
    goal = np.array([0.49, 0.14]) + rng.uniform(-0.035, 0.035, 2)
    root = ET.parse(model_path).getroot()
    root.find("compiler").set("meshdir", str((model_path.parent / "assets").resolve()))
    world = root.find("worldbody")
    for name in ("object1", "object2"):
        world.remove(world.find(f"body[@name='{name}']"))
    world.find("body[@name='floor']/geom").set("rgba", ".18 .23 .27 1")
    ET.SubElement(
        world,
        "geom",
        name="table",
        type="box",
        pos=vec([0.48, 0, TABLE / 2]),
        size=vec([0.29, 0.36, TABLE / 2]),
        rgba=".71 .60 .46 1",
    )
    ET.SubElement(
        world,
        "light",
        pos="1 -1 1.6",
        dir="-.5 .5 -1",
        diffuse=".7 .7 .7",
        castshadow="false",
    )
    item = ir["item"].lower()
    shape = "cup" if "cup" in item else "triangle" if "triangle" in item else "box"
    half = np.array(
        {
            "cup": [0.025, 0.025, 0.034],
            "triangle": [0.024, 0.018, 0.020],
            "box": [0.026, 0.018, 0.016],
        }[shape]
    )
    blue = ".12 .40 .81 1"
    orange = ".96 .39 .07 1"
    color = orange if "orange" in item else blue
    src_z = TABLE
    if "bowl" in ir["source"].lower():
        bowl = ET.SubElement(world, "body", name="source_bowl", pos=vec([*pos, TABLE]))
        ET.SubElement(
            bowl,
            "geom",
            type="cylinder",
            size=".079 .002",
            pos="0 0 .002",
            rgba=".07 .18 .37 1",
        )
        ring(bowl, 0.077, 0.034, ".07 .18 .37 1")
        src_z += 0.004
    # Place the free-body frame at its support footprint. Add the initial orientation with yaw only.
    obj = ET.SubElement(
        world,
        "body",
        name="item",
        pos=vec([*pos, src_z + 0.001]),
        euler=vec([0, 0, rng.uniform(-0.18, 0.18)]),
    )
    ET.SubElement(obj, "freejoint", name="item_joint")
    if shape == "cup":
        ET.SubElement(
            obj,
            "geom",
            type="cylinder",
            size=vec([half[0], 0.002]),
            pos="0 0 .002",
            rgba=color,
            density="350",
        )
        ring(obj, half[0] - 0.0025, 2 * half[2], color, count=12)
    elif shape == "triangle":
        a, b, h = half
        vertices = [
            [x, y, z] for z in (0, 2 * h) for x, y in ((-a, -b), (a, -b), (0, b))
        ]
        ET.SubElement(
            root.find("asset"),
            "mesh",
            name="triangle_proxy",
            vertex=vec(np.ravel(vertices)),
        )
        ET.SubElement(
            obj, "geom", type="mesh", mesh="triangle_proxy", rgba=color, mass=".04"
        )
    else:
        ET.SubElement(
            obj,
            "geom",
            type="box",
            size=vec(half),
            pos=vec([0, 0, half[2]]),
            rgba=color,
            mass=".05",
        )
    plate = "plate" in ir["destination"].lower()
    width = np.array([0.084, 0.084] if plate else [0.083, 0.064])
    rim = 0.006 if plate else 0.030
    dst = ET.SubElement(world, "body", name="destination", pos=vec([*goal, TABLE]))
    color = (
        ".53 .58 .60 1"
        if plate
        else ".23 .29 .34 1"
        if "case" in ir["destination"]
        else ".62 .68 .61 1"
    )
    ET.SubElement(
        dst,
        "geom",
        name="support",
        type="cylinder" if plate else "box",
        size=vec([width[0], 0.003] if plate else [*width, 0.003]),
        pos="0 0 .003",
        rgba=color,
    )
    if not plate:
        for k in (0, 1):
            for sign in (-1, 1):
                sizes = list(width) + [rim / 2]
                sizes[k] = 0.002
                loc = [0, 0, rim / 2]
                loc[k] = sign * (width[k] + 0.002)
                ET.SubElement(
                    dst, "geom", type="box", size=vec(sizes), pos=vec(loc), rgba=color
                )
    hand = world.find(".//body[@name='hand']")
    ET.SubElement(
        hand, "site", name="policy_tcp", pos="0 0 .103", size=".001", rgba="0 0 0 0"
    )
    model = mj.MjModel.from_xml_string(ET.tostring(root, encoding="unicode"))
    model.opt.timestep = DT
    if multicontact:
        model.opt.enableflags |= int(mj.mjtEnableBit.mjENBL_MULTICCD)
    return model, dict(
        shape=shape, half=half, goal=goal, width=width, rim=rim, plate=plate
    )


class Trial:
    def __init__(self, model, layout, ir, source):
        self.m = model
        self.d = mj.MjData(model)
        self.kin = mj.MjData(model)
        self.layout = layout
        self.ir = ir
        self.source = source
        self.arm = np.array([model.joint(f"joint{i}").qposadr[0] for i in range(1, 8)])
        self.dof = np.array([model.joint(f"joint{i}").dofadr[0] for i in range(1, 8)])
        self.tcp = model.site("policy_tcp").id
        self.item = model.body("item").id
        self.fingers = [model.body(s).id for s in ("left_finger", "right_finger")]
        self.support = model.geom("support").id
        self.d.qpos[self.arm] = HOME
        for i in (1, 2):
            self.d.qpos[model.joint(f"finger_joint{i}").qposadr] = 0.04
        self.d.ctrl[7] = 255
        self.ref = HOME.copy()
        self.d.ctrl[:7] = HOME
        self.steps = 0
        self.samples = []
        self.commands = []
        self.states = []
        self.ever_pinched = False
        self.held_lift = 0.0
        self.baseline = None
        self.released = False
        self.closed = False
        mj.mj_forward(model, self.d)
        self.advance(220)
        self.baseline = self.item_pose()[0].copy()

    def item_pose(self):
        rot = self.d.xmat[self.item].reshape(3, 3)
        half = self.layout["half"]
        return self.d.xpos[self.item] + rot @ [0, 0, half[2]], rot

    def contacts(self):
        touch = set()
        on_support = False
        for c in self.d.contact:
            ga, gb = int(c.geom1), int(c.geom2)
            ba, bb = self.m.geom_bodyid[[ga, gb]]
            if self.item not in (ba, bb) or c.dist > 0.0001:
                continue
            touch.add(int(bb if ba == self.item else ba))
            on_support |= self.support in (ga, gb)
        return all(b in touch for b in self.fingers), bool(on_support)

    def item_vertices(self):
        half = self.layout["half"]
        p, rot = self.item_pose()
        if self.layout["shape"] == "triangle":
            xy = [(-half[0], -half[1]), (half[0], -half[1]), (0, half[1])]
        elif self.layout["shape"] == "cup":
            xy = [
                (half[0] * np.cos(a), half[1] * np.sin(a))
                for a in np.linspace(0, 2 * np.pi, 48, endpoint=False)
            ]
        else:
            xy = [(x, y) for x in [-half[0], half[0]] for y in [-half[1], half[1]]]
        vertices = np.array([[x, y, z] for x, y in xy for z in [-half[2], half[2]]])
        return vertices @ rot.T + p

    def advance(self, n):
        for _ in range(n):
            # The position actuators drive the real dynamics, with arm gravity compensation.
            self.d.ctrl[:7] = self.ref * (
                -self.m.actuator_biasprm[:7, 1] / self.m.actuator_gainprm[:7, 0]
            )
            self.d.qfrc_applied[self.dof] = self.d.qfrc_bias[self.dof]
            mj.mj_step(self.m, self.d)
            self.steps += 1
            if self.steps % 5 == 0:
                pinched, supported = self.contacts()
                pos, rot = self.item_pose()
                if self.closed and pinched and self.baseline is not None:
                    self.ever_pinched = True
                    self.held_lift = max(
                        self.held_lift, float(pos[2] - self.baseline[2])
                    )
                if self.steps % 20 == 0:
                    self.states.append(self.d.qpos.copy())
                    self.samples.append(
                        dict(
                            t=round(self.d.time, 3),
                            tcp=self.d.site_xpos[self.tcp].round(5).tolist(),
                            object_xyz=pos.round(5).tolist(),
                            object_quat_xyzw=Rotation.from_matrix(rot)
                            .as_quat()
                            .round(5)
                            .tolist(),
                            both_pads=pinched,
                            support=supported,
                            command=len(self.commands) - 1,
                            panda_joints_rad=self.d.qpos[self.arm].round(5).tolist(),
                            jaw_width_m=round(
                                float(
                                    sum(
                                        self.d.qpos[
                                            self.m.joint(f"finger_joint{i}").qposadr[0]
                                        ]
                                        for i in (1, 2)
                                    )
                                ),
                                5,
                            ),
                        )
                    )

    def record(self, name, **args):
        frame = sys._getframe(1)
        while frame and (
            frame.f_code.co_filename != "<predicted_policy>"
            or frame.f_code.co_name != "transfer"
        ):
            frame = frame.f_back
        self.commands.append(
            dict(
                api=name,
                t=round(self.d.time, 3),
                line=frame.f_lineno if frame else None,
                **args,
            )
        )

    def get_object_pose(self, object_name, return_bbox_extent=False):
        self.record("get_object_pose", label=object_name)
        L = self.layout
        goal = L["goal"]
        width = L["width"]
        rim = L["rim"]
        if object_name in (
            self.ir["item"],
            self.ir["item"] + " at the " + self.ir["source"],
        ):
            p, rot = self.item_pose()
            q = np.roll(Rotation.from_matrix(rot).as_quat(), 1)
            ext = 2 * L["half"]
        elif object_name == self.ir["destination"]:
            p = np.r_[goal, TABLE + rim / 2]
            q = [1, 0, 0, 0]
            ext = np.r_[2 * width, rim]
        elif object_name in [
            prefix + self.ir["destination"]
            for prefix in ("inside floor of the ", "flat upper surface of the ")
        ]:
            p = np.r_[goal, TABLE + 0.006]
            q = [1, 0, 0, 0]
            ext = np.r_[1.8 * width, 0.0]
        else:
            raise ValueError(f"Unresolved scene object: {object_name}")
        self.commands[-1].update(
            center_xyz=np.asarray(p).round(7).tolist(),
            quaternion_wxyz=np.asarray(q).round(7).tolist(),
            extent_xyz=np.asarray(ext).round(7).tolist(),
        )
        return p, np.array(q), np.asarray(ext) if return_bbox_extent else None

    def sample_grasp_pose(self, object_name):
        self.record("sample_grasp_pose", label=object_name)
        if object_name != self.ir["item"] + " at the " + self.ir["source"]:
            raise ValueError(object_name)
        return self.item_pose()[0], DOWN.copy()

    def capture_depth(self, center, half_extent, pitch, eye_offset_xy=(0.0, 0.0)):
        """Return optical depth, first-hit geometry ID, intrinsics and camera pose."""
        offset = np.array([*eye_offset_xy, 0.65])
        distance_to_center = np.linalg.norm(offset)
        forward = -offset / distance_to_center
        right = np.cross(forward, [0.0, 1.0, 0.0])
        right /= np.linalg.norm(right)
        # A fresh top-down camera crop, padded around the queried destination.
        nx, ny = 2 * np.ceil(half_extent / pitch).astype(int) + 3
        intrinsics = np.array(
            [
                [distance_to_center / pitch, 0, (nx - 1) / 2],
                [0, distance_to_center / pitch, (ny - 1) / 2],
                [0, 0, 1.0],
            ]
        )
        pose = np.eye(4)
        pose[:3, :3] = np.column_stack([right, np.cross(forward, right), forward])
        pose[:3, 3] = center + offset
        v, u = np.indices((ny, nx))
        rays = (
            np.stack([u, v, np.ones_like(u)], axis=-1).reshape(-1, 3)
            @ np.linalg.inv(intrinsics).T
        )
        rays /= np.linalg.norm(rays, axis=1, keepdims=True)
        world_rays = np.ascontiguousarray(rays @ pose[:3, :3].T)
        hit = np.empty(len(rays), dtype=np.int32)
        distance = np.empty(len(rays))
        mj.mj_multiRay(
            self.m,
            self.d,
            pose[:3, 3].copy(),
            world_rays.ravel(),
            np.array([1, 1, 1, 0, 0, 0], dtype=np.uint8),
            1,
            -1,
            hit,
            distance,
            len(rays),
            distance_to_center + 0.25,
        )
        depth = (distance * rays[:, 2]).reshape(ny, nx)
        return depth, hit.reshape(ny, nx), intrinsics, pose

    def get_support_region(self, destination, relation):
        """Acquire metric depth with a simulated pinhole camera and oracle pixel labels."""
        label = (
            "inside floor of the " if relation == "in" else "flat upper surface of the "
        ) + destination
        patch, _, _ = self.get_object_pose(label, True)
        _, _, destination_extent = self.get_object_pose(destination, True)
        half_extent = destination_extent[:2] / 2 + 0.012
        pitch = 0.0025
        depth, hit, intrinsics, pose = self.capture_depth(patch, half_extent, pitch)
        origin, pitch, mask = support_from_depth(
            depth,
            hit == self.support,
            intrinsics,
            pose,
            patch[:2],
            half_extent,
            patch[2],
            pitch,
        )
        self.record(
            "get_support_region",
            label=destination,
            relation=relation,
            pitch_m=pitch,
            origin_xy=origin.tolist(),
            mask_shape=list(mask.shape),
            mask_packbits_hex=np.packbits(mask).tobytes().hex(),
            visible_cells=int(mask.sum()),
        )
        return origin, pitch, mask

    def solve(self, p, rotation):
        k = self.kin
        m = self.m
        k.qpos[:] = self.d.qpos
        k.qpos[self.arm] = self.ref
        jp = np.zeros((3, m.nv))
        jr = np.zeros_like(jp)
        for _ in range(50):
            mj.mj_kinematics(m, k)
            mj.mj_comPos(m, k)
            ep = p - k.site_xpos[self.tcp]
            er = (
                rotation
                * Rotation.from_matrix(k.site_xmat[self.tcp].reshape(3, 3)).inv()
            ).as_rotvec()
            if np.linalg.norm(ep) < 0.0004 and np.linalg.norm(er) < 0.008:
                break
            mj.mj_jacSite(m, k, jp, jr, self.tcp)
            J = np.vstack([jp[:, self.dof], jr[:, self.dof]])
            dq = J.T @ np.linalg.solve(J @ J.T + 0.0002 * np.eye(6), np.r_[ep, er])
            k.qpos[self.arm] += dq * min(1.0, 0.15 / max(abs(dq).max(), 1e-9))
            k.qpos[self.arm] = np.clip(
                k.qpos[self.arm], m.jnt_range[:7, 0] + 0.002, m.jnt_range[:7, 1] - 0.002
            )
        self.ref = k.qpos[self.arm].copy()

    def move(self, p, rotation):
        start = self.d.site_xpos[self.tcp].copy()
        initial = Rotation.from_matrix(self.d.site_xmat[self.tcp].reshape(3, 3))
        angular = (rotation * initial.inv()).as_rotvec()
        stages = max(
            3,
            int(
                np.ceil(
                    max(
                        np.linalg.norm(p - start) / 0.006,
                        np.linalg.norm(angular) / 0.075,
                    )
                )
            ),
        )
        for step in range(1, stages + 1):
            f = step / stages
            self.solve(
                start + f * (p - start), Rotation.from_rotvec(f * angular) * initial
            )
            self.advance(15)
        # Finish a blocking move on measured TCP convergence, with a bounded wait for contacts.
        for _ in range(60):
            self.advance(10)
            current = Rotation.from_matrix(self.d.site_xmat[self.tcp].reshape(3, 3))
            if (
                np.linalg.norm(self.d.site_xpos[self.tcp] - p) < 0.002
                and (rotation * current.inv()).magnitude() < 0.025
            ):
                break
        return float(np.linalg.norm(self.d.site_xpos[self.tcp] - p))

    def goto_pose(self, position, quaternion_wxyz, z_approach=0.0):
        p = np.array(position, float)
        rot = Rotation.from_quat(np.roll(quaternion_wxyz, -1))
        self.record(
            "goto_pose",
            target=p.round(6).tolist(),
            quaternion_wxyz=np.asarray(quaternion_wxyz).round(6).tolist(),
            approach=float(z_approach),
        )
        if z_approach:
            self.move(p + rot.apply([0, 0, -z_approach]), rot)
        err = self.move(p, rot)
        self.commands[-1]["measured_endpoint_error_m"] = round(err, 5)

    def close_gripper(self):
        self.record("close_gripper")
        self.closed = True
        self.d.ctrl[7] = 0
        self.advance(240)

    def open_gripper(self):
        self.record("open_gripper")
        self.released |= self.closed
        self.closed = False
        self.d.ctrl[7] = 255
        self.advance(240)

    def run(self):
        namespace = {
            name: getattr(self, name)
            for name in [
                "get_object_pose",
                "get_support_region",
                "sample_grasp_pose",
                "goto_pose",
                "open_gripper",
                "close_gripper",
            ]
        }
        failure = None
        try:
            exec(
                compile(self.source, "<predicted_policy>", "exec"), namespace, namespace
            )
        except (RuntimeError, ValueError) as exc:
            failure = str(exc)
        before = self.item_pose()[0].copy()
        self.advance(500)
        pos, _ = self.item_pose()
        L = self.layout
        off = pos[:2] - L["goal"]
        vertices = self.item_vertices()
        footprint = vertices[:, :2] - L["goal"]
        if L["plate"]:
            inside = np.max(np.linalg.norm(footprint, axis=1)) <= L["width"][0]
        else:
            inside = np.all(np.abs(footprint) <= L["width"])
        touching_hand = False
        for contact in self.d.contact:
            bodies = set(self.m.geom_bodyid[[contact.geom1, contact.geom2]])
            if (
                self.item in bodies
                and bodies.intersection([*self.fingers, self.m.body("hand").id])
                and contact.dist <= 0.0001
            ):
                touching_hand = True
        _, supported = self.contacts()
        drift = float(np.linalg.norm(pos - before))
        gap = vertices[:, 2].min() - (TABLE + 0.006)
        placed = bool(
            self.released
            and not touching_hand
            and inside
            and supported
            and abs(gap) <= 0.01
            and drift < 0.005
        )
        return dict(
            policy_error=failure,
            completed=failure is None,
            grasp_contact=self.ever_pinched,
            final_hand_contact=touching_hand,
            lift_m=round(self.held_lift, 4),
            released=self.released,
            inside=bool(inside),
            support_contact=supported,
            final_xy_error_m=round(float(np.linalg.norm(off)), 4),
            support_gap_m=round(float(gap), 4),
            settle_drift_m=round(drift, 4),
            placed=placed,
            success=bool(placed and self.ever_pinched and self.held_lift >= 0.02),
            duration_s=round(self.d.time, 3),
            program_result=namespace.get("RESULT"),
        )

    def video(self, path, ffmpeg):
        size = (640, 360)
        cam = mj.MjvCamera()
        cam.azimuth = 137
        cam.elevation = -24
        cam.distance = 1.0
        cam.lookat[:] = [0.36, 0.01, 0.28]
        options = mj.MjvOption()
        options.geomgroup[3:] = 0
        with mj.Renderer(self.m, size[1], size[0]) as renderer:
            proc = subprocess.Popen(
                [
                    ffmpeg,
                    "-loglevel",
                    "error",
                    "-y",
                    "-f",
                    "rawvideo",
                    "-pix_fmt",
                    "rgb24",
                    "-s",
                    "640x360",
                    "-framerate",
                    str(FPS),
                    "-i",
                    "-",
                    "-an",
                    "-c:v",
                    "libx264",
                    "-threads",
                    "2",
                    "-crf",
                    "24",
                    "-pix_fmt",
                    "yuv420p",
                    "-movflags",
                    "+faststart",
                    str(path),
                ],
                stdin=subprocess.PIPE,
            )
            try:
                for qpos in self.states:
                    self.kin.qpos[:] = qpos
                    mj.mj_forward(self.m, self.kin)
                    renderer.update_scene(self.kin, camera=cam, scene_option=options)
                    proc.stdin.write(renderer.render().tobytes())
            finally:
                proc.stdin.close()
                if proc.wait():
                    raise RuntimeError("Video encoding failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--assets", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    parser.add_argument("--clips", nargs="*")
    parser.add_argument("--video", action="store_true")
    parser.add_argument(
        "--legacy-contacts",
        action="store_true",
        help="Reproduce the original single-contact solver for comparison",
    )
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    dirs = sorted(
        p
        for p in args.assets.iterdir()
        if p.is_dir() and (p / f"policy_{p.name}.ir.json").exists()
    )
    for directory in dirs:
        clip = directory.name
        if args.clips and clip not in args.clips:
            continue
        ir = json.loads((directory / f"policy_{clip}.ir.json").read_text())
        code = (directory / f"policy_{clip}.py").read_bytes()
        out = args.output / clip
        out.mkdir(parents=True, exist_ok=True)
        for seed in args.seeds:
            model, layout = scene(
                args.model, ir, seed, multicontact=not args.legacy_contacts
            )
            trial = Trial(model, layout, ir, code.decode())
            result = trial.run()
            result.update(
                seed=seed,
                clip=clip,
                policy_sha256=hashlib.sha256(code).hexdigest(),
                model="CaP-X Panda",
                perception="oracle object bounds and grasp; raycast depth with oracle support segmentation",
                multicontact=not args.legacy_contacts,
                shape=layout["shape"],
                destination_xy=layout["goal"].round(5).tolist(),
                initial_object_xyz=trial.baseline.round(5).tolist(),
            )
            (out / f"trial-{seed}.json").write_text(
                json.dumps(
                    dict(
                        result=result,
                        commands=trial.commands,
                        samples=trial.samples,
                        sample_hz=FPS,
                    ),
                    separators=(",", ":"),
                    allow_nan=False,
                )
                + "\n"
            )
            print(clip, seed, result, flush=True)
            if args.video:
                trial.video(out / f"trial-{seed}.mp4", args.ffmpeg)


if __name__ == "__main__":
    main()
