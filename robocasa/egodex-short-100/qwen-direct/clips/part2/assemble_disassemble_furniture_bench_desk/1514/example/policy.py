# Disassemble the white table desk by removing the top piece
p, q = sample_grasp_pose("white table desk top piece")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Lift the top piece
goto_pose(p + np.array([0, 0, 0.1]), q, z_approach=0.0)
open_gripper()
# Place the top piece on the table
goto_pose(p + np.array([0, 0, -0.1]), q, z_approach=0.0)
