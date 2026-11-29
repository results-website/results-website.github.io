p, q = sample_grasp_pose("white plastic table")
goto_pose(p, q, z_approach=0.06)
close_gripper()
open_gripper()
