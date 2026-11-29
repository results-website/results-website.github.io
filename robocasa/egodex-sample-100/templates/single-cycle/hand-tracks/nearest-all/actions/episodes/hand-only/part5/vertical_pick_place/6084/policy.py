from timed_hand import TimedHand, run_hands


def phase_1_carry_tissue(right):
    # 0–0.3 s · right hand picks up tissue from table
    right.begin(frame=0, position=[0.4832, -0.14056, 0.25605], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=5)
    right.translate([-0.02298, 0.08432, 0.0051], turn_deg=[-20.97463, -5.96346, 14.91181], frames=8)

def phase_2_carry_tissue(right):
    # 0.3–1.4 s · right hand carries tissue to container and drops it inside
    right.begin(frame=9, position=[0.45676, -0.03532, 0.26322], xyzw=[0.96157, 0.14435, 0.07759, 0.22027])
    right.translate([-0.0033, 0.05812, -0.04284], turn_deg=[-35.46554, -7.51614, 16.14897], frames=11)
    right.approach_grasp(start=9, at=21, locate=lambda: sample_grasp_pose('tissue'))
    right.close_at(frame=21)
    right.lift(meters=0.12635, drift_xy=[0.07734, -0.00236], turn_deg=[16.85128, -2.08667, -1.33879], frames=9)
    right.translate([0.05263, -0.0195, -0.00707], turn_deg=[2.79489, -6.69013, -5.1313], frames=5)
    right.lower(meters=0.0205, drift_xy=[-0.00376, -0.01442], turn_deg=[4.26458, -9.48656, -5.07114], frames=7)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_tissue(right)
    phase_2_carry_tissue(right)
    run_hands({'right': right}, frame_count=46, step=advance_frame)


perform()
