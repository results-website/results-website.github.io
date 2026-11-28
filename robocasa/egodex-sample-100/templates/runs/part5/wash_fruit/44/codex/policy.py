from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'fruit'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.47431, -0.06978, 0.32422], [1, 0, 0, 0])
right.translate([-0.01316, -0.00291, 0.00261], [1.05777, -1.64797, 1.82102], 37)
right.translate([-0.04084, -0.00758, 0.00925], [3.02497, -2.18569, -0.53972], 38)
right.translate([-0.08775, -0.06516, -0.00793], [18.46567, -4.76348, -11.31491], 37)
right.lift(0.11918, [0.11441, -0.07757], [-14.92432, -29.91292, -0.21354], 38)
right.lower(0.13777, [-0.06697, 0.04274], [-7.33476, -11.89554, -41.12078], 37)
right.lower(0.08695, [0.05098, 0.05203], [-23.63997, 15.99368, 22.97241], 37)
right.translate([0.13747, 0.07544, -0.06596], [30.37811, 65.63683, 20.1799], 38)
right.translate([-0.20581, -0.01771, 0.08813], [-3.36759, -11.06936, -12.2668], 37)
right.open_at(174)
right.close_at(184)
right.open_at(234)

run_together({'right': right}, 300, step=advance_frame)
