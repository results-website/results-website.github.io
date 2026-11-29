# Grasp the power strip
sample_grasp_pose("power_strip")

# Move to the plug
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Insert the plug into the socket
close_gripper()
