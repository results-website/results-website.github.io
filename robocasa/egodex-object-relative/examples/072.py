import numpy as np

item = get_object_pose('white lid', return_bbox_extent=True)
receiver = get_object_pose('plastic container', return_bbox_extent=True)
grip_xyz, grip_quat = sample_grasp_pose('white lid')
up = np.array([0., 0., 1.])
axis = receiver.center - item.center
axis[2] = 0.
distance = np.linalg.norm(axis)
if distance == 0:
    raise ValueError("Pickup and receiver need a resolved transfer axis")
axis = axis / distance
side = np.cross(up, axis)
receiver_along = np.abs(axis @ receiver.axes) @ receiver.size
receiver_across = np.abs(side @ receiver.axes) @ receiver.size
goal = receiver.center + (-0.0573 * receiver_along) * axis + (-0.231 * receiver_across) * side
goal = goal + (0.2754 * receiver.span[2]) * up
release = goal + (grip_xyz - item.center)
goto_pose(grip_xyz, grip_quat)
close_gripper()
bend = grip_xyz + 0.4273 * (release - grip_xyz)
bend = bend + distance * (0.0603 * side + 0.3165 * up)
goto_pose(bend, grip_quat)
goto_pose(release, grip_quat)
open_gripper()
