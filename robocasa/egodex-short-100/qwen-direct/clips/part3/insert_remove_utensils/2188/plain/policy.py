# Grasp the yellow utensil
sample_grasp_pose("yellow_utensil")

# Move to the container
goto_pose(container_pose, container_quat)

# Insert the yellow utensil into the container
close_gripper()

# Repeat for the blue utensil
sample_grasp_pose("blue_utensil")
goto_pose(container_pose, container_quat)
close_gripper()
