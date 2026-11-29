# Pick up the pink duck and place it vertically on the transparent container
p, q = sample_grasp_pose("pink duck")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Move to the transparent container
container_pos, container_quat, _ = get_object_pose("transparent container")
# Place the duck vertically on the container
goto_pose(container_pos + np.array([0, 0, 0.05]), container_quat, z_approach=0.06)
open_gripper()
