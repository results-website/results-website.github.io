# Sample grasp pose for the leftmost block
p, q = sample_grasp_pose("leftmost_block")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the block
close_gripper()

# Move the block away from the structure
goto_pose(p + np.array([0.1, 0, 0]), q, z_approach=0.06)

# Open the gripper to release the block
open_gripper()
