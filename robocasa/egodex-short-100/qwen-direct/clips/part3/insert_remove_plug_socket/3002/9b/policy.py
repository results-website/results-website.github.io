# Move to the power strip and grasp it
p_strip, q_strip = sample_grasp_pose("power strip")
goto_pose(p_strip, q_strip, z_approach=0.06)
close_gripper()

# Move to the socket and insert the plug
p_socket, q_socket = sample_grasp_pose("socket")
goto_pose(p_socket, q_socket, z_approach=0.06)
open_gripper()
