# Sample grasp pose for the white object
p, q = sample_grasp_pose("white object")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the object
close_gripper()

# Move to the target position on the table
target_position = np.array([0.0, 0.0, 0.0])  # Adjust based on actual target location
target_quaternion = np.array([0.0, 0.0, 0.0, 1.0])  # Identity quaternion
goto_pose(target_position, target_quaternion, z_approach=0.0)

# Open the gripper to release the object
open_gripper()
