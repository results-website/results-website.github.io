# Move to the power strip on the blue tablecloth
goto_pose(power_strip_position, power_strip_quaternion)

# Grasp the power strip
sample_grasp_pose(power_strip)

# Open the gripper to prepare for plug insertion
open_gripper()

# Move to the plug location
goto_pose(plug_position, plug_quaternion)

# Grasp the plug
sample_grasp_pose(plug)

# Close the gripper to hold the plug
close_gripper()

# Move to the power strip socket
goto_pose(power_strip_socket_position, power_strip_socket_quaternion)

# Insert the plug into the socket
# Approximation: Move the plug into the socket with a slight downward motion
goto_pose(power_strip_socket_position, power_strip_socket_quaternion, z_approach=-0.05)
