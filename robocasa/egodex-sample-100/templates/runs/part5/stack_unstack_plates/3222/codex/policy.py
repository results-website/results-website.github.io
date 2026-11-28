from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plates'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.60019, -0.12066, 0.34032], [1, 0, 0, 0])
right.turn([-19.58531, 16.8632, 10.05357], [-0.00367, 0.00378, 0.00671], 22)
right.translate([-0.02028, 0.04288, 0.00272], [-9.97644, -7.0746, 11.65614], 23)
right.translate([0.01326, -0.04233, 0.00013], [0.01097, 8.46933, -15.98054], 23)
right.translate([0.00372, -0.00059, -0.00682], [13.84738, -2.87683, -9.71901], 22)
right.close_at(0)

run_together({'right': right}, 91, step=advance_frame)
