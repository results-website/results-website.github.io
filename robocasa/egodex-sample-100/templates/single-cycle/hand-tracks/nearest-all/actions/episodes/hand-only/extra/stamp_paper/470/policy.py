from timed_hand import TimedHand, run_hands


def phase_1_carry_wooden_block(right):
    # 0–0.5 s · picks up a wooden block from the box
    right.begin(frame=0, position=[0.4782, -0.01556, 0.30486], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.approach_grasp(start=0, at=8, locate=lambda: sample_grasp_pose('wooden block'))
    right.close_at(frame=8)
    right.translate([-0.01637, 0.07006, -0.05156], turn_deg=[-44.27993, 23.42488, 17.17523], frames=14)

def phase_2_carry_wooden_block(right):
    # 0.5–1.1 s · places the wooden block on top of another wooden block
    right.begin(frame=15, position=[0.46423, 0.05825, 0.24571], xyzw=[0.88743, 0.14183, -0.19867, 0.39101])
    right.translate([0.00712, 0.00371, -0.00142], turn_deg=[-1.40564, 1.49662, -0.1074], frames=11)
    right.translate([0.04176, -0.04561, 0.01765], turn_deg=[23.20126, 11.9322, -14.22964], frames=6)

def phase_3_carry_wooden_block(right):
    # 1.1–1.8 s · picks up a wooden block from the box
    right.begin(frame=33, position=[0.52098, 0.00693, 0.25126], xyzw=[0.92625, 0.10423, -0.31511, 0.17859])
    right.open_at(frame=44)
    right.lower(meters=0.02562, drift_xy=[-0.00311, 0.00872], turn_deg=[-44.00974, -21.23007, 10.36901], frames=16)
    right.translate([0.00331, -0.0052, -0.00174], turn_deg=[8.64752, 1.72984, -1.58877], frames=4)

def phase_4_carry_wooden_block(right):
    # 1.8–2.5 s · places the wooden block on top of another wooden block
    right.begin(frame=54, position=[0.52035, 0.0066, 0.22105], xyzw=[0.8747, 0.0343, -0.15681, 0.45731])
    right.translate([0.00567, 0.00089, 0.01016], turn_deg=[-5.19539, 4.024, -2.12699], frames=8)
    right.translate([-0.02196, -0.0416, 0.04111], turn_deg=[42.64611, -4.22198, -6.91105], frames=6)
    right.translate([-0.01821, -0.01245, -0.02261], turn_deg=[1.99395, -0.34771, 1.19042], frames=6)

def phase_5_carry_wooden_block(right):
    # 2.5–3.1 s · picks up a wooden block from the box
    right.begin(frame=75, position=[0.48569, -0.04778, 0.24168], xyzw=[0.9779, 0.03526, -0.16341, 0.12559])
    right.turn(rotvec_deg=[-8.14718, -7.96683, 1.7481], drift_m=[-0.0061, 0.00784, -0.00692], frames=17)

def phase_6_carry_wooden_block(right):
    # 3.1–3.7 s · places the wooden block on top of another wooden block
    right.begin(frame=93, position=[0.47966, -0.03975, 0.2344], xyzw=[0.97463, 0.02968, -0.09545, 0.20025])
    right.translate([-0.00394, 0.01528, -0.01611], turn_deg=[-35.45857, 7.56577, 4.37546], frames=17)

def phase_7_carry_wooden_block(right):
    # 3.7–4.3 s · picks up a wooden block from the box
    right.begin(frame=111, position=[0.47455, -0.03199, 0.21309], xyzw=[0.87568, 0.04861, -0.15785, 0.45376])
    right.approach_grasp(start=111, at=112, locate=lambda: sample_grasp_pose('wooden block'))
    right.close_at(frame=112)
    right.turn(rotvec_deg=[2.10398, -10.95915, 2.99789], drift_m=[-0.00246, 0.00527, 0.00765], frames=6)
    right.translate([0.03363, -0.01301, 0.01497], turn_deg=[0.94443, 30.41079, -8.16971], frames=11)

def phase_8_carry_wooden_block(right):
    # 4.3–5.2 s · places the wooden block on top of another wooden block
    right.begin(frame=129, position=[0.51969, -0.03927, 0.26219], xyzw=[0.88749, 0.07106, -0.31177, 0.33183])
    right.lift(meters=0.04186, drift_xy=[0.00418, 0.00688], turn_deg=[23.12904, -8.19882, -7.78163], frames=3)
    right.translate([-0.02523, 0.0384, 0.01398], turn_deg=[10.92945, 0.42196, 5.00141], frames=4)
    right.translate([-0.02435, 0.04169, -0.03005], turn_deg=[-4.57363, 2.18452, 5.49305], frames=6)
    right.lower(meters=0.04145, drift_xy=[-0.00656, 0.00499], turn_deg=[-22.26475, -7.06998, 5.56108], frames=13)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_wooden_block(right)
    phase_2_carry_wooden_block(right)
    phase_3_carry_wooden_block(right)
    phase_4_carry_wooden_block(right)
    phase_5_carry_wooden_block(right)
    phase_6_carry_wooden_block(right)
    phase_7_carry_wooden_block(right)
    phase_8_carry_wooden_block(right)
    run_hands({'right': right}, frame_count=158, step=advance_frame)


perform()
