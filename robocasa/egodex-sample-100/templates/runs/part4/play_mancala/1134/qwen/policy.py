from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'board'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48, 0.0, 0.32], [1, 0, 0, 0])
right.turn([-8.34313, 42.92942, -3.99234], [-0.01522, 0.02858, 0.03173], 78)
right.translate([0.00352, -0.01403, -0.00607], [8.51337, -4.78875, 2.37416], 78)
right.translate([-0.01828, 0.05143, -0.0335], [1.34274, -19.95838, -7.47925], 77)
right.translate([0.03071, -0.0482, -0.01897], [11.20735, -19.28736, 5.52444], 78)
right.close_at(0)

run_together({'right': right}, 312, step=advance_frame)
