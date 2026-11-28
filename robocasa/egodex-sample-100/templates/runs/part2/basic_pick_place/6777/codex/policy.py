from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'wooden piece'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.35878, 0.16321, 0.3067], [1, 0, 0, 0])
left.hold(10)
left.hold(10)
left.hold(11)
left.hold(10)
left.translate([0.0034, 8e-05, 0.00055], [13.38354, 4.05236, -0.43514], 10)
left.hold(11)
left.translate([0.00275, -0.0014, 0.00098], [-9.31775, -3.22321, -1.6917], 10)
left.hold(10)
left.open_at(46)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.60122, -0.16321, 0.3333], [1, 0, 0, 0])
right.hold(10)
right.lift(0.12185, [-0.01101, 0.07439], [-23.57707, -2.3256, 24.84534], 10)
right.translate([0.03059, 0.10244, 0.0051], [-40.96579, 29.6846, 15.26209], 11)
right.translate([0.03729, 0.11557, 0.00917], [0.97248, -9.63069, 7.34386], 10)
right.translate([0.0345, 0.17439, -0.04219], [7.80539, -1.43468, 9.83345], 10)
right.translate([-0.01254, -0.08384, 0.01839], [12.46931, -1.8666, -5.5855], 11)
right.translate([-0.05175, -0.28473, -0.06648], [23.42903, -8.5802, -37.34127], 10)
right.translate([-0.02078, -0.07306, -0.04401], [27.51625, -3.46419, -14.14529], 10)
right.close_at(0)
right.open_at(24)

run_together({'left': left, 'right': right}, 83, step=advance_frame)
