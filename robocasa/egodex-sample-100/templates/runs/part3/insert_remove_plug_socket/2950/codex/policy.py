from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plug'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.51418, 0.1914, 0.31761], [1, 0, 0, 0])
left.translate([0.1275, -0.01652, 0.00591], [20.52303, -18.32565, 18.30669], 43)
left.translate([0.00045, -0.00042, -0.0003], [6.0387, -2.24803, -1.558], 43)
left.hold(42)
left.translate([-0.13004, 0.01906, -0.00161], [-25.85642, 12.09615, -14.95139], 43)
left.close_at(0)
left.open_at(20)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.44582, -0.1914, 0.32239], [1, 0, 0, 0])
right.translate([0.20683, 0.08828, 0.04601], [-30.34943, -2.74478, -22.46102], 43)
right.turn([-3.79814, -17.61798, 18.54429], [-0.05695, 0.03796, 0.01032], 43)
right.translate([-0.05995, -0.0599, -0.02276], [-14.37467, -3.23541, -13.82507], 42)
right.translate([-0.09271, -0.05504, -0.02777], [45.46328, 29.2933, 15.81417], 43)
right.close_at(0)
right.open_at(16)
right.close_at(91)
right.open_at(114)

run_together({'left': left, 'right': right}, 172, step=advance_frame)
