import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

item_center, item_quat, item_size = get_object_pose('hand sanitizer bottle', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('hand sanitizer bottle')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

goal_center, goal_quat, goal_size = get_object_pose('clear plastic container', return_bbox_extent=True)
goal_axes = Rotation.from_quat(np.roll(goal_quat, -1)).as_matrix()
goal_span = np.abs(goal_axes) @ goal_size
if np.any(item_span[:2] > goal_span[:2]):
    long_axis = item_axes[:, np.argmax(item_size)]
    vertical = up if long_axis[2] >= 0 else -up
    turn_axis = np.cross(long_axis, vertical)
    sine = np.linalg.norm(turn_axis)
    if sine > 0.001:
        turn = Rotation.from_rotvec(turn_axis / sine * np.arctan2(sine, np.dot(long_axis, vertical)))
        grip_xyz = grip_xyz + (max(item_size) / 2 + 0.04) * up
        goto_pose(grip_xyz, grip_quat)
        grip_offset = turn.apply(grip_offset)
        grip_quat = np.roll((turn * Rotation.from_quat(np.roll(grip_quat, -1))).as_quat(), 1)
        goto_pose(grip_xyz, grip_quat)
        item_span = np.abs(turn.as_matrix() @ item_axes) @ item_size
landing = goal_center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (item_span[2] - goal_span[2]) / 2 + 0.004
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
