# Move to the first die and grasp it
p1, q1 = sample_grasp_pose("die_1")
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Move to the second die and grasp it
p2, q2 = sample_grasp_pose("die_2")
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Move to the third die and grasp it
p3, q3 = sample_grasp_pose("die_3")
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Move to the fourth die and grasp it
p4, q4 = sample_grasp_pose("die_4")
goto_pose(p4, q4, z_approach=0.06)
close_gripper()

# Move to the fifth die and grasp it
p5, q5 = sample_grasp_pose("die_5")
goto_pose(p5, q5, z_approach=0.06)
close_gripper()

# Move to the sixth die and grasp it
p6, q6 = sample_grasp_pose("die_6")
goto_pose(p6, q6, z_approach=0.06)
close_gripper()
