import numpy as np

up = np.array([0., 0., 1.])

brace_center = get_object_pose('lamp base').center
brace_xyz, brace_quat = sample_grasp_pose('lamp base', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('lamp bulb', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('lamp bulb', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

forward = grip_xyz - brace_xyz
forward[2] = 0.0
if np.linalg.norm(forward) < 0.001:
    raise ValueError('The two grasp positions do not define a horizontal direction')
forward = forward / np.linalg.norm(forward)
pull_offset_m = [0.15, 0.07, 0.014]
sideways = np.cross(up, forward)
grip_xyz = grip_xyz + pull_offset_m[0] * forward + pull_offset_m[1] * sideways + pull_offset_m[2] * up
goto_pose_arm1(grip_xyz, grip_quat)

goal_pose = get_object_pose('lamp base', return_bbox_extent=True)
landing = goal_pose.center.copy()
landing[2] += (goal_pose.span[2] + item_pose.span[2]) / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm1(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(release_xyz, grip_quat)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)
