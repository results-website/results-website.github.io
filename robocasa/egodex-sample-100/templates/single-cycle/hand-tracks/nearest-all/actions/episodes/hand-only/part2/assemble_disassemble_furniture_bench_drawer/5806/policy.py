from timed_hand import TimedHand, run_hands


def phase_1_other_box(left, right):
    # 0–0.4 s · person picks up a small white box
    left.begin(frame=0, position=[0.56982, 0.21392, 0.23228], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=11)
    right.begin(frame=0, position=[0.40326, -0.10124, 0.26139], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00974, 0.07581, 0.01197], turn_deg=[-7.45326, 6.73875, 3.89341], frames=11)

def phase_2_other_box(left, right):
    # 0.4–1.8 s · person stacks two boxes on top of each other
    left.begin(frame=12, position=[0.57024, 0.2107, 0.23101], xyzw=[0.99995, -0.00891, -0.00479, -0.00242])
    left.translate([0.00106, -0.01048, 0.00094], turn_deg=[0.55323, 0.87246, -1.56384], frames=16)
    left.translate([-0.02056, -0.1342, 0.05922], turn_deg=[6.89153, -2.75462, -27.76326], frames=7)
    left.translate([-0.03824, -0.08965, 0.02291], turn_deg=[30.08625, -18.76168, -14.39635], frames=5)
    left.translate([0.01141, -0.02248, -0.02404], turn_deg=[-6.74272, 14.2216, -3.63358], frames=13)
    right.begin(frame=12, position=[0.41784, -0.0044, 0.26813], xyzw=[0.99412, 0.03672, -0.06841, 0.07544])
    right.lower(meters=0.0548, drift_xy=[0.01117, 0.04208], turn_deg=[-14.42896, 10.35613, 3.75746], frames=10)
    right.close_at(frame=26)
    right.translate([-0.02312, -0.05133, 0.02639], turn_deg=[3.24175, -3.71398, -0.39694], frames=7)
    right.translate([0.02901, -0.06274, 0.01367], turn_deg=[3.23805, -4.12685, -12.02662], frames=7)
    right.translate([0.01379, -0.00052, 0.00425], turn_deg=[1.29778, 1.14177, -1.55076], frames=17)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_box(left, right)
    phase_2_other_box(left, right)
    run_hands({'left': left, 'right': right}, frame_count=77, step=advance_frame)


perform()
