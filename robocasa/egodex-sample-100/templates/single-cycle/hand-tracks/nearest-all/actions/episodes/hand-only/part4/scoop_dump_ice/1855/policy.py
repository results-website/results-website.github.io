from timed_hand import TimedHand, run_hands


def phase_1_carry_yellow_cup(left):
    # 0–0.3 s · picks up the yellow cup
    left.begin(frame=0, position=[0.48107, 0.11673, 0.39802], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=2)
    left.lower(meters=0.09747, drift_xy=[0.0278, -0.01651], turn_deg=[19.80619, 39.05648, -5.60495], frames=8)

def phase_2_use_tool_yellow_cup(left):
    # 0.3–1.9 s · pours water from the yellow cup into the gray tray
    left.begin(frame=9, position=[0.51526, 0.10425, 0.2633], xyzw=[-0.90809, 0.05529, 0.37764, 0.17234])
    left.approach_grasp(start=9, at=11, locate=lambda: sample_grasp_pose('yellow cup'))
    left.close_at(frame=11)
    left.translate([0.02213, 0.01972, -0.00072], turn_deg=[-17.91175, -6.12712, 9.25243], frames=5)
    left.lift(meters=0.08166, drift_xy=[-0.03056, -0.03665], turn_deg=[-3.05791, -19.91961, -5.52605], frames=6)
    left.translate([-0.03289, -0.08457, -0.02196], turn_deg=[21.76923, -3.8819, -12.13413], frames=5)
    left.lower(meters=0.0689, drift_xy=[-0.02147, -0.05151], turn_deg=[32.22203, -5.6083, -4.66799], frames=6)
    left.lower(meters=0.03126, drift_xy=[0.01882, 0.01993], turn_deg=[23.58723, -12.00472, 7.93327], frames=17)
    left.open_at(frame=56)
    left.lift(meters=0.0615, drift_xy=[0.02543, 0.04893], turn_deg=[-12.6773, -13.9126, 10.71757], frames=8)


def perform():
    left = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_yellow_cup(left)
    phase_2_use_tool_yellow_cup(left)
    run_hands({'left': left}, frame_count=61, step=advance_frame)


perform()
