# Assemble a square table on a wooden table
# The table has four legs and a central base

# Grasp the table base
p_base, q_base = sample_grasp_pose("table_base")
goto_pose(p_base, q_base, z_approach=0.06)
close_gripper()

# Grasp one of the table legs
p_leg1, q_leg1 = sample_grasp_pose("table_leg1")
goto_pose(p_leg1, q_leg1, z_approach=0.06)
close_gripper()

# Place the leg on the base
goto_pose(p_base + np.array([0.05, 0.0, 0.0]), q_base, z_approach=0.06)
open_gripper()

# Grasp the second leg
p_leg2, q_leg2 = sample_grasp_pose("table_leg2")
goto_pose(p_leg2, q_leg2, z_approach=0.06)
close_gripper()

# Place the second leg on the base
goto_pose(p_base + np.array([0.0, 0.05, 0.0]), q_base, z_approach=0.06)
open_gripper()

# Grasp the third leg
p_leg3, q_leg3 = sample_grasp_pose("table_leg3")
goto_pose(p_leg3, q_leg3, z_approach=0.06)
close_gripper()

# Place the third leg on the base
goto_pose(p_base + np.array([0.05, 0.05, 0.0]), q_base, z_approach=0.06)
open_gripper()

# Grasp the fourth leg
p_leg4, q_leg4 = sample_grasp_pose("table_leg4")
goto_pose(p_leg4, q_leg4, z_approach=0.06)
close_gripper()

# Place the fourth leg on the base
goto_pose(p_base + np.array([0.0, 0.0, 0.0]), q_base, z_approach=0.06)
open_gripper()
