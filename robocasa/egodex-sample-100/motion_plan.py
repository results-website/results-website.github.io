"""A source-frame clock for coordinated CaP-X pose and gripper commands (30 Hz)."""

import numpy as np
from scipy.spatial.transform import Rotation, Slerp


class ArmPlan:
    def __init__(self, move, open_gripper, close_gripper, relative_to=None):
        self.move = move
        self.open = open_gripper
        self.close = close_gripper
        self.reference = relative_to
        self.knots = []
        self.events = []
        self.active = []
        self.frame = 0

    def begin(self, frame, position, xyzw):
        self.frame = float(frame)
        self.pos = np.array(position, float)
        self.rot = Rotation.from_quat(xyzw)
        self.active.append([frame, frame])
        self._save()

    def _save(self):
        self.knots.append((self.frame, self.pos.copy(), self.rot.as_quat()))
        self.active[-1][1] = self.frame

    def translate(self, delta_m, turn_deg, frames):
        self.pos += np.array(delta_m)
        self.rot = Rotation.from_rotvec(np.radians(turn_deg)) * self.rot
        self.frame += frames
        self._save()

    # Each primitive retains small measured deviations from its principal motion.
    stroke = translate

    def lift(self, meters, drift_xy, turn_deg, frames):
        self.translate([*drift_xy, meters], turn_deg, frames)

    def lower(self, meters, drift_xy, turn_deg, frames):
        self.translate([*drift_xy, -meters], turn_deg, frames)

    def turn(self, rotvec_deg, drift_m, frames):
        self.translate(drift_m, rotvec_deg, frames)

    def hold(self, frames):
        self.frame += frames
        self._save()

    def open_at(self, frame):
        self.events.append((frame, self.open))

    def close_at(self, frame):
        self.events.append((frame, self.close))

    def targets(self, frames):
        times, positions, rotations = zip(*self.knots)
        positions = np.asarray(positions)
        xyz = np.column_stack([np.interp(frames, times, p) for p in positions.T])
        quat = Slerp(times, Rotation.from_quat(rotations))(
            np.clip(frames, times[0], times[-1])
        ).as_quat()
        valid = np.zeros(len(frames), bool)
        for a, b in self.active:
            valid |= (frames >= a - 1e-5) & (frames <= b + 1e-5)
        return xyz, quat, valid


def run_together(arms, frame_count, step):
    """Dispatch goals on one clock. The adapter advances both controllers in step()."""
    frames = np.arange(frame_count)
    targets = {side: arm.targets(frames) for side, arm in arms.items()}
    for side, arm in arms.items():
        if arm.reference is not None:
            targets[side][0][:] += targets[arm.reference][0]
    events = {s: dict(a.events) for s, a in arms.items()}
    for t in frames:
        for side, arm in arms.items():
            xyz, quat, valid = targets[side]
            if valid[t]:
                arm.move(xyz[t], np.roll(quat[t], 1))
            if t in events[side]:
                events[side][t]()
        step(int(t))
