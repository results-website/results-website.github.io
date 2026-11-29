p, q = sample_grasp_pose("bread")
goto_pose(p, q, z_approach=0.06)
close_gripper()
goto_pose(p + np.array([0, 0, 0.1]), q, z_approach=0.0)  # lift slightly to orient vertically
goto_pose(p + np.array([0, 0, 0.05]), q, z_approach=0.0)  # adjust to vertical position
open_gripper()
