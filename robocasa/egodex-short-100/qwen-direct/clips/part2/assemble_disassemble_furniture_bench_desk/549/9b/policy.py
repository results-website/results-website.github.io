# Sample grasp pose for the white object
p, q = sample_grasp_pose("white object")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the object
close_gripper()

# Move the object to a new position
new_position = np.array([0.1, 0.1, 0.0])  # Example new position
new_quaternion = np.array([0.0, 0.0, 0.0, 1.0])  # Example new orientation
goto_pose(new_position, new_quaternion, z_approach=0.06)

# Open the gripper to release the object
open_gripper()
