# Assemble the square table by placing the legs into the base
p, q = sample_grasp_pose("table leg")
goto_pose(p, q, z_approach=0.06)
close_gripper()
p, q = sample_grasp_pose("table base")
goto_pose(p, q, z_approach=0.06)
open_gripper()
# Place the leg into the base
goto_pose(p + np.array([0, 0, 0.05]), q, z_approach=0.0)
close_gripper()
