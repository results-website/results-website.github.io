import numpy as np

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

item_pose = get_object_pose('red plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('red plate', arm_name='arm0')
goto_pose_arm0(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm0()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.019, -0.057])
margin = (table_pose.span[:2] - item_pose.span[:2]) / 2
landing[:2] = np.clip(landing[:2], table_pose.center[:2] - margin, table_pose.center[:2] + margin)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm0(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm0(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm0(release_xyz, grip_quat)
open_gripper_arm0()
goto_pose_arm0(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('green plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('green plate', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.002, 0.012])
margin = (table_pose.span[:2] - item_pose.span[:2]) / 2
landing[:2] = np.clip(landing[:2], table_pose.center[:2] - margin, table_pose.center[:2] + margin)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm1(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(release_xyz, grip_quat)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('yellow plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('yellow plate', arm_name='arm0')
goto_pose_arm0(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm0()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.008, -0.027])
margin = (table_pose.span[:2] - item_pose.span[:2]) / 2
landing[:2] = np.clip(landing[:2], table_pose.center[:2] - margin, table_pose.center[:2] + margin)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm0(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm0(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm0(release_xyz, grip_quat)
open_gripper_arm0()
goto_pose_arm0(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('blue plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('blue plate', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.003, 0.006])
margin = (table_pose.span[:2] - item_pose.span[:2]) / 2
landing[:2] = np.clip(landing[:2], table_pose.center[:2] - margin, table_pose.center[:2] + margin)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm1(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(release_xyz, grip_quat)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)
