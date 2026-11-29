# Place the first plate
p1, q1 = sample_grasp_pose("plate1")
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Place the second plate
p2, q2 = sample_grasp_pose("plate2")
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Place the third plate
p3, q3 = sample_grasp_pose("plate3")
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Place the fourth plate
p4, q4 = sample_grasp_pose("plate4")
goto_pose(p4, q4, z_approach=0.06)
close_gripper()
