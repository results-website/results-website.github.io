# Pick up the plush rabbit and place it back on the table
p, q = sample_grasp_pose("plush rabbit")
goto_pose(p, q, z_approach=0.06)
close_gripper()
goto_pose(p, q, z_approach=0.0)  # Place it back on the table
open_gripper()
