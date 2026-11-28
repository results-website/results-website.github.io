import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    # Maintain supporting contact during manipulation.
    brace, brace_q = sample_grasp_pose('spray bottle')
    open_gripper_arm1()
    goto_pose_arm1(brace, brace_q, z_approach=0.05)
    close_gripper_arm1()

    cloth = 'cloth'
    area = 'work surface'
    # Robot starts with the cloth lying loose.
    grasp, q = sample_grasp_pose(cloth)
    open_gripper_arm0()
    goto_pose_arm0(grasp, q, z_approach=0.06)
    close_gripper_arm0()
    lifted = grasp + np.array([0., 0., .06])
    goto_pose_arm0(lifted, q)
    held, _, extent = get_object_pose(cloth, return_bbox_extent=True)
    if held[2] < grasp[2] + .018:
        raise RuntimeError("Cloth did not lift.")
    tool_to_bottom = lifted[2] - (held[2] - extent[2] / 2)
    # Source frames 0–0
    wipe = ClothMotion(area, q, tool_to_bottom, (0.0626, 0.1654))
    wipe.lower_at(0.0526, 0.1502)
    # Source frames 0–23
    wipe.stroke(forward=-0.0748, left=-0.3156, via=[(-0.0116, -0.0503), (-0.0524, -0.2167), (-0.0682, -0.2779), (-0.0572, -0.292), (-0.0128, -0.2864)])
    # Source frames 23–30
    wipe.stroke(forward=0.0469, left=0.0412)
    # Source frames 30–35
    wipe.stroke(forward=-0.0436, left=-0.0232)
    # Source frames 35–40
    wipe.stroke(forward=0.0385, left=0.0224)
    # Source frames 40–45
    wipe.stroke(forward=-0.0478, left=-0.0174)
    # Source frames 45–54
    wipe.stroke(forward=0.0363, left=0.0424, via=[(0.0326, 0.0177)])
    # Source frames 54–55
    wipe.carry_to(0.0106, -0.0862, clearance=0.0383)
    # Source frames 55–63
    wipe.carry_to(0.0449, 0.076, clearance=0.0389)
    # Source frames 63–64
    wipe.lower_at(0.0453, 0.0897)
    # Source frames 64–89
    wipe.stroke(forward=-0.0068, left=0.0261, via=[(-0.0089, 0.0263)])
    # Source frames 89–91
    wipe.stroke(forward=0.0014, left=-0.0025)
    # Source frames 91–92
    wipe.carry_to(0.0392, 0.1076, clearance=0.0422)
    # Source frames 92–95
    wipe.carry_to(0.0257, 0.0677, clearance=0.0903)
    # Source frames 95–102
    wipe.carry_to(-0.016, -0.0755, clearance=0.0405)
    # Source frames 102–103
    wipe.lower_at(-0.0221, -0.0889)
    # Source frames 103–113
    wipe.stroke(forward=-0.0247, left=-0.0118, via=[(-0.0015, -0.0091), (0.0226, 0.0083)])
    # Source frames 113–119
    wipe.stroke(forward=0.0446, left=0.0298, via=[(0.0423, 0.023)])
    # Source frames 119–124
    wipe.stroke(forward=-0.0339, left=-0.0221)
    # Source frames 124–158
    wipe.stroke(forward=0.0975, left=0.2584, via=[(0.0296, 0.0137), (0.0087, 0.002), (0.0272, 0.0241), (0.0577, 0.0823), (0.0937, 0.222)])
    # Source frames 158–181
    wipe.stroke(forward=-0.0016, left=-0.0058)
    # Source frames 181–182
    wipe.carry_to(0.0567, 0.1537, clearance=0.0405)
    # Source frames 182–184
    wipe.carry_to(0.0404, 0.1238, clearance=0.0689)
    # Source frames 184–189
    wipe.carry_to(-0.0276, 0.0007, clearance=0.0788)
    # Source frames 189–191
    wipe.carry_to(-0.041, -0.035, clearance=0.0477)
    # Source frames 191–192
    wipe.lower_at(-0.0393, -0.0449)
    # Source frames 192–193
    wipe.stroke(forward=0.0065, left=-0.0045)
    # Source frames 193–199
    wipe.stroke(forward=0.0401, left=0.0202)
    # Source frames 199–205
    wipe.stroke(forward=-0.0503, left=-0.0201)
    # Source frames 205–211
    wipe.stroke(forward=0.0621, left=0.0488)
    # Source frames 211–218
    wipe.stroke(forward=-0.06, left=-0.0563, via=[(-0.0141, -0.0101), (-0.0557, -0.0474)])
    # Source frames 218–224
    wipe.stroke(forward=0.0476, left=0.0414, via=[(0.0455, 0.034)])
    # Source frames 224–230
    wipe.stroke(forward=-0.0693, left=-0.0494)
    # Source frames 230–236
    wipe.stroke(forward=0.0472, left=0.0297)
    # Source frames 236–240
    wipe.stroke(forward=-0.0293, left=-0.0206)
    # Source frames 240–246
    wipe.stroke(forward=0.0356, left=0.0278)
    # Source frames 246–252
    wipe.stroke(forward=-0.048, left=-0.0377)
    # Source frames 252–258
    wipe.stroke(forward=0.0423, left=0.0447)
    # Source frames 258–259
    wipe.carry_to(-0.0085, -0.0075, clearance=0.0316)
    # Source frames 259–267
    wipe.carry_to(0.0498, 0.1235, clearance=0.0333)
    # Source frames 267–268
    wipe.lower_at(0.054, 0.1311)
    # Source frames 268–299
    wipe.stroke(forward=0.0031, left=0.0043)


    # Release after the working hand finishes.
    open_gripper_arm1()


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
        goto_pose_arm0(target, self.q)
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
