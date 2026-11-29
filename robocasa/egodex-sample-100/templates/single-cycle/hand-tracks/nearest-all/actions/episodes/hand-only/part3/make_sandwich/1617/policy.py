from timed_hand import TimedHand, run_hands


def phase_1_carry_crayon(left, right):
    # 0–0.3 s · picks up crayon from paper
    left.begin(frame=0, position=[0.46542, -0.00015, 0.22042], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=8)
    right.begin(frame=0, position=[0.46971, -0.08731, 0.29811], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=8)
    right.lower(meters=0.04568, drift_xy=[0.01638, 0.00838], turn_deg=[-17.80231, 15.57255, -3.8661], frames=8)

def phase_2_carry_crayon_box(right):
    # 0.3–0.7 s · picks up crayon box
    right.begin(frame=9, position=[0.48902, -0.07861, 0.23985], xyzw=[0.97235, -0.03435, -0.16104, 0.16558])
    right.translate([0.0039, 0.03506, 0.02548], turn_deg=[-10.5264, 12.39012, -2.23021], frames=6)
    right.translate([-0.00993, 0.0725, 0.05472], turn_deg=[43.54741, 13.67014, 10.10361], frames=5)

def phase_3_carry_crayon_box(right):
    # 0.7–1.2 s · places crayon box on bed
    right.begin(frame=21, position=[0.48026, 0.05457, 0.33692], xyzw=[0.91496, 0.19044, -0.33193, -0.12807])
    right.lift(meters=0.03003, drift_xy=[0.00048, 0.02679], turn_deg=[8.56599, -26.51162, -7.62734], frames=7)
    right.lower(meters=0.02376, drift_xy=[0.00115, 0.01852], turn_deg=[-23.06664, -9.83073, -5.50904], frames=8)

def phase_4_carry_crayon():
    # 1.2–1.4 s · picks up crayon from box
    pass  # No continuous hand pose in this window.

def phase_5_carry_crayon():
    # 1.4–1.8 s · places crayon on bed
    pass  # No continuous hand pose in this window.


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_crayon(left, right)
    phase_2_carry_crayon_box(right)
    phase_3_carry_crayon_box(right)
    phase_4_carry_crayon()
    phase_5_carry_crayon()
    run_hands({'left': left, 'right': right}, frame_count=37, step=advance_frame)


perform()
