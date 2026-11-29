# Move to the black plug on the table
goto_pose(plug_position, plug_quaternion)

# Grasp the black plug
sample_grasp_pose("plug")
close_gripper()

# Move to the socket
goto_pose(socket_position, socket_quaternion)

# Insert the plug into the socket
open_gripper()
