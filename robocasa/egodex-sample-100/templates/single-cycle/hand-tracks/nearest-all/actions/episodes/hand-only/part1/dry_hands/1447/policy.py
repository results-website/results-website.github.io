from timed_hand import TimedHand, run_hands


def phase_1_use_tool_screwdriver(right):
    # 0–10 s · The right hand holds a red-handled screwdriver and applies downward pressure to turn a screw into a green block held steady by the left hand.
    right.begin(frame=0, position=[0.48369, -0.0049, 0.2379], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=10)
    right.approach_grasp(start=11, at=23, locate=lambda: sample_grasp_pose('screwdriver'))
    right.close_at(frame=23)
    right.open_at(frame=61)
    right.approach_grasp(start=155, at=170, locate=lambda: sample_grasp_pose('screwdriver'))
    right.close_at(frame=170)
    right.lower(meters=0.01716, drift_xy=[-0.00582, 0.00317], turn_deg=[-15.80036, 8.38401, 11.97821], frames=299)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_use_tool_screwdriver(right)
    run_hands({'right': right}, frame_count=300, step=advance_frame)


perform()
