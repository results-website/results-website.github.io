from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'legos'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.5069, 0.15168, 0.31017], [1, 0, 0, 0])
left.translate([0.10194, -0.02798, 0.03766], [-4.45654, -6.82731, 15.94579], 66)
left.translate([-0.00347, -0.00804, 0.00018], [4.83084, -4.43367, -4.80845], 66)
left.translate([-0.00083, 0.001, 0.00172], [-6.68971, -1.02575, 5.4576], 65)
left.translate([-0.04085, 0.00472, 0.0], [7.86443, -13.29231, 8.58122], 66)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.4531, -0.15168, 0.32983], [1, 0, 0, 0])
right.translate([0.10979, 0.08822, 0.04523], [-16.51589, 0.85158, -4.43], 66)
right.translate([0.00368, -0.00814, 0.01463], [-5.1264, 10.10076, 15.09077], 66)
right.translate([-0.00484, -0.01179, 0.01995], [-0.73192, 1.80891, -13.93174], 65)
right.stroke([0.0375, 0.02691, -0.01444], [-6.83096, -5.2666, -3.40765], 58)
right.stroke([-0.05898, -0.05324, 0.04089], [5.83802, -10.30138, 2.75918], 8)

run_together({'left': left, 'right': right}, 264, step=advance_frame)
