import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    cloth = 'fixture wiping cloth'
    surface = 'surface'
    grasp, wrist = sample_grasp_pose(cloth)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()
    lifted = grasp + [0, 0, 0.06]
    goto_pose(lifted, wrist)
    held, _, size = get_object_pose(cloth, return_bbox_extent=True)
    if held[2] < grasp[2] + 0.018:
        raise RuntimeError("Cloth did not lift")
    tool_to_bottom = lifted[2] - (held[2] - size[2] / 2)

    forward, left = -0.0353, 0.0603
    strokes = 10
    wipe = ClothMotion(surface, wrist, tool_to_bottom, [abs(forward) / 2, abs(left) / 2])
    wipe.lower_at(-forward / 2, -left / 2)
    for stroke in range(strokes):
        direction = 1 if stroke % 2 == 0 else -1
        wipe.stroke(forward=direction * forward, left=direction * left)


class ClothMotion:
    def __init__(self, area, q, tool_to_bottom, footprint_half):
        center, quat, size = get_object_pose(area, return_bbox_extent=True)
        self.axes = Rotation.from_quat(np.roll(quat, -1)).as_matrix()
        self.up = self.axes[:, 2]
        self.origin = center + self.up * (size[2] / 2 + tool_to_bottom)
        self.q = q
        usable = np.asarray(size[:2]) / 2 - .025
        if np.any(usable <= 0):
            raise RuntimeError("Wipe area is too small for the cloth.")
        self.scale = min(1., float(np.min(usable / np.maximum(footprint_half, .001))))
        self.last_xy = None
        self.height = .06

    def move(self, forward, left, height):
        xy = np.array([forward, left])
        target = self.origin + self.axes[:, :2] @ (self.scale * xy) + self.up * height
        goto_pose(target, self.q)
        self.last_xy, self.height = xy, height

    def lower_at(self, forward, left):
        self.move(forward, left, max(.02, self.height))
        self.move(forward, left, -.001)

    def stroke(self, forward, left, via=()):
        origin = self.last_xy.copy()
        for offset in (*via, (forward, left)):
            self.move(*(origin + offset), -.001)

    def carry_to(self, forward, left, clearance):
        if self.height < .001 and self.last_xy is not None:
            self.move(*self.last_xy, clearance)
        self.move(forward, left, clearance)



perform()
