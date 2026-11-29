# Insert USB into white USB hub
p1, q1 = sample_grasp_pose("black USB")
p2, q2 = sample_grasp_pose("white USB")
goto_pose(p1, q1, z_approach=0.06)
close_gripper()
goto_pose(p2, q2, z_approach=0.06)
close_gripper()
