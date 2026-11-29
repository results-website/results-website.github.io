p, q = sample_grasp_pose("plush")
goto_pose(p, q, z_approach=0.06)
close_gripper()
goto_pose(p, q, z_approach=0.0)  # place vertically (same pose as grasp)
