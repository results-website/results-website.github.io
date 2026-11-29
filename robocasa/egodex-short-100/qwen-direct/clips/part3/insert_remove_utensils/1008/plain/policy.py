# Grasp the colorful utensils on the table
sample_grasp_pose('utensils')

# Move to the container on the table
goto_pose(container_position, container_quaternion)

# Insert the utensils into the container
close_gripper()
