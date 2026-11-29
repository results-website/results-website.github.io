# Grasp the plush object
sample_grasp_pose("plush_object")

# Move to the container
goto_pose(container_pose, container_quat)

# Place the plush object vertically in the container
close_gripper()
