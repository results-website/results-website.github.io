from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'airpods'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50373, 0.14546, 0.32144], [1, 0, 0, 0])
left.turn([42.96794, -17.39808, -9.0737], [-0.0133, -0.00846, 0.00124], 12)
left.turn([-20.8548, -1.18582, -21.40418], [-0.02963, -0.02464, 0.00936], 12)
left.hold(11)
left.translate([0.01445, 0.00418, 0.00628], [11.32258, 3.29545, 2.74153], 12)
left.close_at(15)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45627, -0.14546, 0.31856], [1, 0, 0, 0])
right.translate([-0.00875, 0.01241, 0.0131], [-12.82576, 9.68527, 6.8045], 12)
right.turn([48.60831, 3.13754, 6.1695], [-5e-05, 0.01455, -0.00386], 12)
right.translate([-0.00179, 0.00244, 0.00981], [-6.52502, -1.60747, 0.22031], 11)
right.translate([0.00209, -0.00445, 0.00174], [-20.15579, -0.58486, -1.81508], 12)

run_together({'left': left, 'right': right}, 48, step=advance_frame)
