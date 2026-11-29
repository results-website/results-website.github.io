# Pick up the clear tupperware from the shelf with the right hand and place it back on the wooden table.
p, q = sample_grasp_pose("clear tupperware")
goto_pose(p, q, z_approach=0.06)
close_gripper()
goto_pose(p + np.array([0.0, 0.0, 0.05]), q, z_approach=0.0)  # lift slightly to move
goto_pose(p + np.array([0.1, 0.0, 0.0]), q, z_approach=0.0)  # move to table
open_gripper()  # place on table
