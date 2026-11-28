from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'tablecloth'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.42799, 0.28343, 0.3261], [1, 0, 0, 0])
left.stroke([0.03196, -0.17806, 0.02288], [-0.1002, 6.49342, -1.34426], 250)
left.stroke([-0.05739, 0.25329, -0.02204], [3.15948, -9.10247, 12.32381], 150)
left.translate([-0.00071, -0.00068, 0.0059], [2.70812, -7.03679, 0.02441], 399)
left.stroke([-0.06707, -0.21851, -0.0032], [33.03044, -6.72664, -14.43945], 299)
left.stroke([0.03425, 0.17014, 0.00472], [7.09907, -6.42886, -2.07587], 100)
left.stroke([0.12895, -0.04067, 0.00219], [-24.82318, 25.15633, 16.91469], 100)
left.stroke([-0.11397, -0.00317, -0.00854], [-16.792, -4.76709, -11.32483], 300)
left.close_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.53201, -0.28343, 0.3139], [1, 0, 0, 0])
right.stroke([0.04074, 0.29241, 0.02556], [-11.33879, -0.06542, 46.86352], 300)
right.stroke([-0.05118, -0.37472, 0.07168], [-18.39946, -15.19099, -81.08438], 100)
right.stroke([0.0859, 0.40434, -0.055], [-22.64792, 34.26971, 39.86667], 249)
right.stroke([0.08923, -0.13878, -0.00827], [40.5468, -2.6628, -30.61921], 150)
right.stroke([0.03624, 0.24127, 0.08565], [-5.04877, -1.18808, 42.80216], 249)
right.stroke([-0.08339, -0.34093, -0.07103], [-28.78529, -11.75286, -11.27548], 150)
right.stroke([0.00162, 0.15793, -0.03353], [32.86757, -6.90728, 7.02217], 300)
right.stroke([-0.14166, -0.17502, -0.00868], [17.16696, -3.42587, -15.474], 100)
right.close_at(0)
right.open_at(50)
right.close_at(107)
right.open_at(296)
right.close_at(370)
right.open_at(728)
right.close_at(845)
right.open_at(1262)
right.close_at(1455)

run_together({'left': left, 'right': right}, 1599, step=advance_frame)
