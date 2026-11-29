# Move to the power strip and grasp it
p, q = sample_grasp_pose("power strip")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Move to the socket and insert the plug
socket_pos, socket_quat, _ = get_object_pose("socket", return_bbox_extent=True)
goto_pose(socket_pos, socket_quat, z_approach=0.06)
open_gripper()  # Release the plug into the socket
