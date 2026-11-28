from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'stool'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50999, 0.20138, 0.32433], [1, 0, 0, 0])
left.translate([0.05036, -0.11338, 0.00168], [34.37573, -10.65627, 24.36263], 44)
left.hold(44)
left.hold(43)
left.translate([-0.04944, 0.11846, -0.00616], [-35.43988, 8.48902, -15.67527], 44)
left.close_at(0)
left.open_at(10)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45001, -0.20138, 0.31567], [1, 0, 0, 0])
right.translate([0.0631, 0.10844, 0.03064], [-9.57151, -5.94696, -15.57805], 44)
right.translate([-0.00183, -0.00082, 0.00141], [-2.83996, -5.73304, 5.59643], 44)
right.turn([-24.90066, 16.53914, -8.20541], [0.01033, -0.05391, 0.02505], 43)
right.translate([-0.0762, -0.08349, -0.05756], [41.51182, 0.46874, 10.54971], 44)
right.open_at(17)

run_together({'left': left, 'right': right}, 176, step=advance_frame)
