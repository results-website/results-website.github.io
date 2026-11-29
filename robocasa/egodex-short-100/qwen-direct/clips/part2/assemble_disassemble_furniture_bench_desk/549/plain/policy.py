# Grasp the white object on the left side of the desk
sample_grasp_pose("white_object_left")

# Move the gripper to the position of the white object on the right side of the desk
goto_pose(position=white_object_right_position, quaternion=white_object_right_quaternion)

# Grasp the white object on the right side of the desk
sample_grasp_pose("white_object_right")

# Move the gripper to the position of the white object in the center of the desk
goto_pose(position=center_object_position, quaternion=center_object_quaternion)

# Grasp the white object in the center of the desk
sample_grasp_pose("center_object")
