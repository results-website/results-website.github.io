# Grasp the white bottle-like object
sample_grasp_pose("bottle")

# Move to the white stand structure
goto_pose(stand_position, stand_quaternion)

# Grasp the stand structure
sample_grasp_pose("stand")

# Attach the bottle to the stand structure
close_gripper()
