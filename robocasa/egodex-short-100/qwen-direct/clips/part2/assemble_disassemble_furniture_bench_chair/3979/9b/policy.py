# Sample grasp pose for the chair object
p, q = sample_grasp_pose("chair")

# Move to the sampled grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the chair
close_gripper()

# Move the chair to a new position on the table
new_position = np.array([0.5, 0.5, 0.0])  # Example new position
new_quaternion = np.array([1.0, 0.0, 0.0, 0.0])  # Example new orientation
goto_pose(new_position, new_quaternion, z_approach=0.06)

# Open the gripper to release the chair
open_gripper()
