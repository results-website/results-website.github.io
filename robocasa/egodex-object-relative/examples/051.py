import numpy as np

item = get_object_pose('red lego block', return_bbox_extent=True)
receiver = get_object_pose('blue plate', return_bbox_extent=True)
grip_xyz, grip_quat = sample_grasp_pose('red lego block')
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
goal = receiver.center + (-0.1633 * receiver_along) * axis + (-0.0765 * receiver_across) * side
goal = goal + (receiver.span[2] + item.span[2]) / 2 * up
release = goal + (grip_xyz - item.center)
goto_pose(grip_xyz, grip_quat)
close_gripper()
bend = grip_xyz + 0.3467 * (release - grip_xyz)
bend = bend + distance * (0.0118 * side + 0.5669 * up)
goto_pose(bend, grip_quat)
goto_pose(release, grip_quat)
open_gripper()
