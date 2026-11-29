# Disassemble the square table by removing the vertical supports
p1, q1 = sample_grasp_pose("vertical_support_1")
p2, q2 = sample_grasp_pose("vertical_support_2")
p3, q3 = sample_grasp_pose("vertical_support_3")

# Grasp and remove first support
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()
goto_pose(p1 + np.array([0, 0, 0.1]), q1, z_approach=0.0)  # lift slightly
open_gripper()
goto_pose(p1 + np.array([0, 0, -0.1]), q1, z_approach=0.0)  # place back down

# Grasp and remove second support
goto_pose(p2, q2, z_approach=0.06)
close_gripper()
goto_pose(p2 + np.array([0, 0, 0.1]), q2, z_approach=0.0)
open_gripper()
goto_pose(p2 + np.array([0, 0, -0.1]), q2, z_approach=0.0)

# Grasp and remove third support
goto_pose(p3, q3, z_approach=0.06)
close_gripper()
goto_pose(p3 + np.array([0, 0, 0.1]), q3, z_approach=0.0)
open_gripper()
goto_pose(p3 + np.array([0, 0, -0.1]), q3, z_approach=0.0)
