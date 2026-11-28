from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plush'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.47129, -0.14564, 0.31993], [1, 0, 0, 0])
right.translate([0.04936, 0.0492, 0.04859], [-32.93707, -2.65238, 20.66893], 14)
right.lift(0.09004, [0.0779, -0.00733], [-7.72312, 5.34542, -12.34735], 14)
right.translate([0.01891, -0.04911, 0.04079], [6.2747, -13.74504, -13.54718], 13)
right.lower(0.13086, [-0.09285, 0.01099], [28.68658, -6.42348, 14.64122], 14)
right.close_at(0)

run_together({'right': right}, 56, step=advance_frame)
