# Disassemble the stool by separating the cup from the base
p_cup, q_cup = sample_grasp_pose("cup")
p_base, q_base = sample_grasp_pose("base")

# Move to the cup and grasp it
goto_pose(p_cup, q_cup, z_approach=0.06)
close_gripper()

# Lift the cup and move it away from the base
goto_pose(p_cup + np.array([0.1, 0, 0]), q_cup, z_approach=0.06)

# Open the gripper to release the cup
open_gripper()
