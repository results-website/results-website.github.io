from timed_hand import TimedHand, run_hands


def phase_1_carry_case(right):
    # 0–0.4 s · picks up case
    right.begin(frame=0, position=[0.52042, -0.0605, 0.26762], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.approach_grasp(start=4, at=9, locate=lambda: sample_grasp_pose('case'))
    right.close_at(frame=9)
    right.translate([-0.09419, 0.0605, -0.04221], turn_deg=[-33.16479, 18.17006, 30.66876], frames=11)

def phase_2_carry_case(left, right):
    # 0.4–0.8 s · holds case
    left.begin(frame=12, position=[0.56528, 0.02186, 0.22405], xyzw=[0.99839, -0.02868, 0.03925, -0.02939])
    left.translate([-0.08756, 0.01702, 0.01352], turn_deg=[-1.34973, -7.32146, -4.22905], frames=11)
    right.begin(frame=12, position=[0.42255, -0.00118, 0.22108], xyzw=[0.90713, 0.25897, -0.15434, 0.29364])
    right.open_at(frame=16)
    right.hold(frames=7)
    right.approach_grasp(start=17, at=20, locate=lambda: sample_grasp_pose('case'))
    right.close_at(frame=20)
    right.lift(meters=0.03251, drift_xy=[0.01996, 0.00723], turn_deg=[21.69202, 8.80628, -11.59762], frames=4)

def phase_3_carry_case(right):
    # 0.8–1.2 s · puts down case
    right.begin(frame=24, position=[0.46043, 0.00689, 0.27236], xyzw=[0.96271, 0.17055, -0.2094, 0.01567])
    right.translate([0.02385, -0.00938, 0.0078], turn_deg=[22.19088, 9.11345, -8.44035], frames=11)

def phase_4_other_case(right):
    # 1.2–2.9 s · taps case
    right.begin(frame=36, position=[0.48291, -0.00171, 0.28123], xyzw=[0.93776, 0.13984, -0.24787, -0.19904])
    right.turn(rotvec_deg=[-16.76786, -3.47535, -1.9158], drift_m=[-0.00383, 0.00798, -0.01532], frames=50)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_case(right)
    phase_2_carry_case(left, right)
    phase_3_carry_case(right)
    phase_4_other_case(right)
    run_hands({'left': left, 'right': right}, frame_count=89, step=advance_frame)


perform()
