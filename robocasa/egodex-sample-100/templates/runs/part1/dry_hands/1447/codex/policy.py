from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'towel'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.49749, 0.11006, 0.27314], [1, 0, 0, 0])
left.hold(75)
left.hold(75)
left.hold(74)
left.hold(75)
left.close_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.46251, -0.11006, 0.36686], [1, 0, 0, 0])
right.stroke([0.04474, -0.05107, -0.01174], [3.00798, -4.90958, 20.40471], 9)
right.stroke([-0.0424, 0.04925, 0.01304], [-7.45041, 3.02936, -19.60048], 66)
right.stroke([0.04501, -0.05064, -0.01287], [6.38187, -3.69546, 22.38936], 9)
right.stroke([-0.04063, 0.04762, 0.01677], [-8.27857, 3.20226, -16.6188], 66)
right.stroke([0.0407, -0.04669, -0.01278], [8.11794, -1.24267, 16.40572], 56)
right.stroke([-0.04791, 0.05246, 0.00737], [-6.57027, -0.35334, -20.33278], 18)
right.translate([0.05337, -0.05701, -0.015], [3.48032, -4.56648, 24.87823], 75)
right.close_at(11)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
