import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

item_pose = get_object_pose('hand sanitizer bottle', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('hand sanitizer bottle')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('clear plastic container', return_bbox_extent=True)
landing_span = item_pose.span
if np.any(item_pose.span[:2] > goal_pose.span[:2]):
    long_axis = item_pose.axes[:, np.argmax(item_pose.size)]
    vertical = up if long_axis[2] >= 0 else -up
    turn_axis = np.cross(long_axis, vertical)
    sine = np.linalg.norm(turn_axis)
    if sine > 0.001:
        turn = Rotation.from_rotvec(turn_axis / sine * np.arctan2(sine, np.dot(long_axis, vertical)))
        grip_xyz = grip_xyz + (max(item_pose.size) / 2 + 0.04) * up
        goto_pose(grip_xyz, grip_quat)
        grip_offset = turn.apply(grip_offset)
        grip_quat = np.roll((turn * Rotation.from_quat(np.roll(grip_quat, -1))).as_quat(), 1)
        goto_pose(grip_xyz, grip_quat)
        landing_span = np.abs(turn.as_matrix() @ item_pose.axes) @ item_pose.size
landing = goal_pose.center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (landing_span[2] - goal_pose.span[2]) / 2 + 0.004
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
