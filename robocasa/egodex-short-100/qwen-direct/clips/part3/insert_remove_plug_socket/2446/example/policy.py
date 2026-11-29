p, q = sample_grasp_pose("black plug")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Move to the socket
socket_pos, socket_q, _ = get_object_pose("socket", return_bbox_extent=True)
goto_pose(socket_pos, socket_q, z_approach=0.06)
# Insert the plug into the socket
open_gripper()
