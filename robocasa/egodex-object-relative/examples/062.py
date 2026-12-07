import numpy as np

item = get_object_pose('green block', return_bbox_extent=True)
receiver = get_object_pose('yellow plate', return_bbox_extent=True)
grip_xyz, grip_quat = sample_grasp_pose('green block')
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
goal = receiver.center + (-0.012 * receiver_along) * axis + (0.0361 * receiver_across) * side
goal = goal + (receiver.span[2] + item.span[2]) / 2 * up
release = goal + (grip_xyz - item.center)
goto_pose(grip_xyz, grip_quat)
close_gripper()
bend = grip_xyz + 0.456 * (release - grip_xyz)
bend = bend + distance * (0.1772 * side + 0.5374 * up)
goto_pose(bend, grip_quat)
bend = grip_xyz + 0.8242 * (release - grip_xyz)
bend = bend + distance * (0.1921 * side + 0.3915 * up)
goto_pose(bend, grip_quat)
goto_pose(release, grip_quat)
open_gripper()

# Withdraw until the volume occupied by the held object clears the landing.
item_half_height = item.span[2] / 2
placed_bottom = goal[2] - item_half_height
placed_top = goal[2] + item_half_height
receiver_top = receiver.center[2] + receiver.span[2] / 2
withdrawal_lift = max(placed_top, receiver_top) - placed_bottom
# Video-measured lift as a fraction of the pickup-to-receiver distance.
withdrawal_fraction = 0.2823
withdrawal_lift = max(withdrawal_lift, withdrawal_fraction * distance)
goto_pose(release + withdrawal_lift * up, grip_quat)
