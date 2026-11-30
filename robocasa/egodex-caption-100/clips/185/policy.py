import numpy as np

up = np.array([0., 0., 1.])

item_pose = get_object_pose('loose lid outside the left cup and the right cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('loose lid outside the left cup and the right cup', arm_name='arm0')
goto_pose_arm0(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm0()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('left cup', return_bbox_extent=True)
landing = goal_pose.center.copy()
landing[2] += (goal_pose.span[2] + item_pose.span[2]) / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm0(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm0(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm0(release_xyz, grip_quat)
open_gripper_arm0()
goto_pose_arm0(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('loose lid outside the left cup and the right cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('loose lid outside the left cup and the right cup', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('right cup', return_bbox_extent=True)
landing = goal_pose.center.copy()
landing[2] += (goal_pose.span[2] + item_pose.span[2]) / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm1(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(release_xyz, grip_quat)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)
