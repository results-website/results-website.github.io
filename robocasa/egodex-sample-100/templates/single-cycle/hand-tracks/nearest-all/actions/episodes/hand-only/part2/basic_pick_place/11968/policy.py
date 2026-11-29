from timed_hand import TimedHand, run_hands


def phase_1_other_toy_orange(right):
    # 0–0.6 s · right hand moves toy orange slightly to the left
    right.begin(frame=0, position=[0.47391, 0.0142, 0.28888], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.01806, drift_xy=[0.00038, 0.00012], turn_deg=[-1.84595, 5.95773, -2.44355], frames=17)

def phase_2_other_toy_banana(right):
    # 0.6–1.9 s · right hand picks up toy banana and turns it over
    right.begin(frame=18, position=[0.47709, 0.01343, 0.26127], xyzw=[0.99793, -0.02394, -0.0556, 0.02156])
    right.lower(meters=0.03273, drift_xy=[0.00329, -0.01234], turn_deg=[-10.71111, 5.24463, -4.93459], frames=6)
    right.approach_grasp(start=20, at=35, locate=lambda: sample_grasp_pose('toy banana'))
    right.close_at(frame=35)
    right.hold(frames=32)

def phase_3_use_tool_toy_banana(right):
    # 1.9–2.9 s · right hand uses toy banana to scoop something into the bowl
    right.begin(frame=57, position=[0.47704, -0.00016, 0.24309], xyzw=[0.98173, -0.07755, -0.09245, 0.14712])
    right.lift(meters=0.0939, drift_xy=[0.01207, -0.00898], turn_deg=[-1.75578, -2.54734, -1.72726], frames=12)
    right.translate([0.08859, -0.12056, -0.0452], turn_deg=[1.95139, 4.01206, -22.97255], frames=17)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_other_toy_orange(right)
    phase_2_other_toy_banana(right)
    phase_3_use_tool_toy_banana(right)
    run_hands({'right': right}, frame_count=94, step=advance_frame)


perform()
