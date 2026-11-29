# Grasp the small white object on the right side of the table
sample_grasp_pose("small_white_object")

# Move the small white object to the center of the table
goto_pose(center_position, quaternion_wxyz)

# Close the gripper to place the object
close_gripper()

# Grasp the small white object on the left side of the table
sample_grasp_pose("small_white_object")

# Move the small white object to the center of the table
goto_pose(center_position, quaternion_wxyz)

# Close the gripper to place the object
close_gripper()
