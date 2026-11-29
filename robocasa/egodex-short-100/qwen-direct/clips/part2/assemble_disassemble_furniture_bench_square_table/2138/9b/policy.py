# Sample grasp pose for the first block
p1, q1 = sample_grasp_pose("block1")
# Move to the grasp pose
goto_pose(p1, q1, z_approach=0.06)
# Close the gripper to grasp the block
close_gripper()

# Sample grasp pose for the second block
p2, q2 = sample_grasp_pose("block2")
# Move to the grasp pose
goto_pose(p2, q2, z_approach=0.06)
# Close the gripper to grasp the block
close_gripper()

# Sample grasp pose for the third block
p3, q3 = sample_grasp_pose("block3")
# Move to the grasp pose
goto_pose(p3, q3, z_approach=0.06)
# Close the gripper to grasp the block
close_gripper()
