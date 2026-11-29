"""Geometry library for compiled policies. All poses share the robot base frame, in meters and WXYZ."""

from dataclasses import dataclass
import numpy as np
from scipy.spatial.transform import Rotation


def transform(p, q):
    t = np.eye(4)
    t[:3, 3] = p
    t[:3, :3] = Rotation.from_quat(np.roll(q, -1)).as_matrix()
    if not np.isfinite(t).all():
        raise ValueError("Nonfinite pose")
    return t


def move(arm, t, approach=0):
    arm.goto_pose(
        t[:3, 3],
        np.roll(Rotation.from_matrix(t[:3, :3]).as_quat(), 1),
        z_approach=approach,
    )


def bounds(robot, name):
    p, q, ext = robot.get_object_pose(name, return_bbox_extent=True)
    ext = np.asarray(ext, float)
    if ext.shape != (3,) or not np.isfinite(ext).all() or np.any(ext < 0):
        raise ValueError("Unusable extent: " + name)
    return transform(p, q), ext


@dataclass
class Grasp:
    name: str
    body_to_tcp: np.ndarray
    ext: np.ndarray


def approach_grasp(robot, arm, name, grasp_pose):
    body, ext = bounds(robot, name)
    p, q = grasp_pose
    tcp = transform(p, q)
    move(arm, tcp, 0.06)
    return Grasp(name, np.linalg.inv(body) @ tcp, ext)


def place(robot, arm, part, landmark, relation, clearance, spacing=0.025):
    body, _ = bounds(robot, part.name)
    target, ext = bounds(robot, landmark)
    half = np.abs(body[:3, :3]) @ part.ext / 2
    thalf = np.abs(target[:3, :3]) @ ext / 2
    if relation in ("ON", "IN"):
        prefix = (
            "inside floor of the " if relation == "IN" else "flat upper surface of the "
        )
        patch, sz = bounds(robot, prefix + landmark)
        phalf = np.abs(patch[:3, :3]) @ sz / 2
        if phalf[2] > 0.01 or np.any(
            abs(patch[:2, 3] - target[:2, 3]) > thalf[:2] + 0.01
        ):
            raise ValueError(
                "A supporting surface could not be localized in " + landmark
            )
        if relation == "IN" and np.any(half[:2] > phalf[:2] + 0.002):
            raise ValueError("The held object does not fit the measured opening")
        xy = patch[:2, 3]
        z = patch[2, 3] + phalf[2]
    else:
        table, sz = bounds(robot, "tabletop support surface")
        z = table[2, 3] + (np.abs(table[:3, :3]) @ sz)[2] / 2
        direction = np.array(
            {"RIGHT": [0, -1], "LEFT": [0, 1], "FRONT": [-1, 0], "BACK": [1, 0]}[
                relation
            ]
        )
        xy = target[:2, 3] + direction * (thalf[:2] + half[:2] + spacing)
        table_half = (np.abs(table[:3, :3]) @ sz)[:2] / 2
        if np.any(abs(xy - table[:2, 3]) + half[:2] > table_half):
            raise ValueError("Placement would extend past the table")
    goal = body.copy()
    goal[:3, 3] = [*xy, z + half[2] + 0.002]
    transit = max(body[2, 3], goal[2, 3], target[2, 3] + thalf[2] + half[2]) + clearance
    high = body.copy()
    high[2, 3] = transit
    move(arm, high @ part.body_to_tcp)
    high[:2, 3] = xy
    move(arm, high @ part.body_to_tcp)
    move(arm, goal @ part.body_to_tcp)


def check_attachment(robot, part, fixture, op):
    """Check the starting relation with live geometry before either gripper moves."""
    f = robot.get_mating_geometry(part, fixture, op)
    seated = transform(f["seated_xyz"], f["seated_wxyz"])
    withdrawing = op in ("EXTRACT", "UNSCREW", "PULL_DRAWER")
    actual, _ = bounds(robot, part)
    displacement = np.linalg.norm(actual[:3, 3] - seated[:3, 3])
    angle = Rotation.from_matrix(actual[:3, :3] @ seated[:3, :3].T).magnitude()
    if withdrawing and (displacement > 0.025 or angle > 0.35):
        raise ValueError("Part is not in the expected seated pose")
    if not withdrawing and displacement < 0.006 and angle < 0.1:
        raise ValueError("Insertion requires a loose part; it is already seated")


def mate(robot, arm, part, fixture, op):
    """The geometry adapter supplies a calibrated mating pose, outward axis, travel, and signed thread turn.
    The seated body pose aligns the part and fixture coordinate frames (including grasp-to-part offset).
    Engagement travel and turns come from the feature model; human wrist excursion cannot measure pitch.
    """
    f = robot.get_mating_geometry(part.name, fixture, op)
    seated = transform(f["seated_xyz"], f["seated_wxyz"])
    axis = np.asarray(f["outward_axis"], float)
    travel = float(f["travel_m"])
    turn = float(f["release_turns"]) if op in ("UNSCREW", "FASTEN") else 0.0
    origin = np.asarray(f["axis_origin"], float)
    if (
        axis.shape != (3,)
        or origin.shape != (3,)
        or not np.isfinite([*axis, *origin, travel, turn]).all()
        or abs(np.linalg.norm(axis) - 1) > 0.01
        or not 0 < travel <= 0.6
        or abs(turn) > 8
    ):
        raise ValueError("Invalid mating calibration")
    if op in ("UNSCREW", "FASTEN") and abs(turn) < 0.001:
        raise ValueError("Missing thread travel")
    withdrawing = op in ("EXTRACT", "UNSCREW", "PULL_DRAWER")

    def at(fraction):
        twist = Rotation.from_rotvec(axis * turn * 2 * np.pi * fraction).as_matrix()
        pose = seated.copy()
        pose[:3, :3] = twist @ seated[:3, :3]
        pose[:3, 3] = (
            origin + twist @ (seated[:3, 3] - origin) + axis * travel * fraction
        )
        return pose @ part.body_to_tcp

    # A keyed part must align outside its socket before following the mating axis.
    if not withdrawing:
        entry = at(1)
        pre = entry.copy()
        pre[:3, 3] += axis * 0.035
        move(arm, pre, 0.04)
        move(arm, entry)
    steps = max(2, int(np.ceil(abs(turn) * 16)), int(np.ceil(travel / 0.02)))
    fractions = (
        np.linspace(0, 1, steps + 1) if withdrawing else np.linspace(1, 0, steps + 1)
    )
    for fraction in fractions[1:]:
        move(arm, at(fraction))


class CapX:
    """Bind stock single-arm or handover controllers; callers supply calibrated mating geometry when required."""

    def __init__(self, controller, *, arms, geometry=None):
        self.controller = controller
        self.arms = arms
        self.geometry = geometry

    def get_object_pose(self, *args, **kwargs):
        return self.controller.get_object_pose(*args, **kwargs)

    def get_mating_geometry(self, *args):
        if self.geometry is None:
            raise RuntimeError("Missing calibrated mating-geometry provider")
        return self.geometry(*args)

    def arm(self, side):
        from types import SimpleNamespace

        name = self.arms[side]
        if name == "single":
            return self.controller
        if name not in ("arm0", "arm1"):
            raise ValueError(name)
        c = self.controller
        return SimpleNamespace(
            sample_grasp_pose=lambda label: c.sample_grasp_pose(label, name),
            **{
                k: getattr(c, k + "_" + name)
                for k in ("goto_pose", "open_gripper", "close_gripper")
            },
        )

    def require(self, sides, fits):
        if len({self.arms.get(s) for s in sides}) != len(sides) or any(
            s not in self.arms for s in sides
        ):
            raise RuntimeError("Independent requested arms unavailable")
        for s in sides:
            self.arm(s)
        for spec in fits:
            self.get_mating_geometry(*spec)


class CalibratedMates:
    """Adapter for feature-local CAD or measured calibrations, indexed by (part, feature, operation).

    Each record binds a stable fixture body via 'anchor'. 'seated_xyz', 'seated_wxyz',
    'outward_axis' and 'axis_origin' are all in that body's local coordinates.
    'travel_m' is travel to clear the connector, or the full drawer extension.
    For threads supply signed 'release_turns' and the checked arm's available 'max_continuous_turns'.
    """

    def __init__(self, controller, records):
        self.controller = controller
        self.records = records

    def __call__(self, part, feature, op):
        spec = self.records.get((part, feature, op))
        if spec is None:
            raise RuntimeError(f"Missing calibrated fit for {part} and {feature}")
        p, q, _ = self.controller.get_object_pose(spec["anchor"])
        frame = transform(p, q)
        seated = frame @ transform(spec["seated_xyz"], spec["seated_wxyz"])
        if (
            op in ("UNSCREW", "FASTEN")
            and abs(spec["release_turns"]) > spec["max_continuous_turns"]
        ):
            raise RuntimeError(
                "Thread operation exceeds the calibrated continuous wrist travel"
            )
        return dict(
            seated_xyz=seated[:3, 3],
            seated_wxyz=np.roll(Rotation.from_matrix(seated[:3, :3]).as_quat(), 1),
            outward_axis=frame[:3, :3] @ spec["outward_axis"],
            axis_origin=(frame @ np.r_[spec["axis_origin"], 1])[:3],
            travel_m=spec["travel_m"],
            release_turns=spec.get("release_turns", 0.0),
        )
