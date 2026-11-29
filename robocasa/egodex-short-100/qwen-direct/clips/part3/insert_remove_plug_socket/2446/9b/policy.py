# Sample grasp pose for the black plug
p_plug, q_plug = sample_grasp_pose("black plug")

# Move to the plug's position and close the gripper
goto_pose(p_plug, q_plug, z_approach=0.06)
close_gripper()

# Sample grasp pose for the socket
p_socket, q_socket = sample_grasp_pose("socket")

# Move to the socket's position and open the gripper
goto_pose(p_socket, q_socket, z_approach=0.06)
open_gripper()

# Move back to the plug's position and close the gripper again
goto_pose(p_plug, q_plug, z_approach=0.06)
close_gripper()

# Move to the socket's position and open the gripper again
goto_pose(p_socket, q_socket, z_approach=0.06)
open_gripper()
