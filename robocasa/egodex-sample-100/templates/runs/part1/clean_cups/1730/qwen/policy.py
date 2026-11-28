from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'cups'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50892, 0.12233, 0.30582], [1, 0, 0, 0])
left.turn([-6.68464, 34.66586, 14.85234], [0.02892, 0.06712, 0.01207], 75)
left.translate([0.00034, -0.00793, -0.01197], [10.12365, -16.91106, -12.37275], 75)
left.translate([-0.0015, 0.00183, 0.0064], [8.09531, -14.91573, 0.91233], 74)
left.turn([-36.17272, 67.82387, -32.18582], [-0.00066, 0.00855, 0.00622], 75)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45108, -0.12233, 0.33418], [1, 0, 0, 0])
right.turn([23.01367, 20.49635, -33.468], [0.02217, -0.05576, -0.01902], 75)
right.stroke([0.03789, 0.13958, 0.06285], [-64.32057, -27.59835, 35.80781], 47)
right.stroke([-0.02398, -0.03972, -0.01448], [30.09758, 29.56089, -3.99649], 28)
right.stroke([0.00306, -0.03549, -0.05114], [13.16958, 4.52116, -10.45163], 18)
right.stroke([0.00227, 0.08528, 0.04921], [-20.58994, 0.49103, 22.02482], 56)
right.translate([0.00365, -0.00769, 0.01004], [6.38519, -2.24177, 1.45234], 75)
right.open_at(0)
right.close_at(36)
right.open_at(74)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
