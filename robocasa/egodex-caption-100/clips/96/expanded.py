import numpy as np

up = np.array([0., 0., 1.])

item_pose = get_object_pose('green plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('green plate')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([0.037, 0.114])
margin = (table_pose.span[:2] - item_pose.span[:2]) / 2
landing[:2] = np.clip(landing[:2], table_pose.center[:2] - margin, table_pose.center[:2] + margin)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('red plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('red plate')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.089, 0.095])
margin = (table_pose.span[:2] - item_pose.span[:2]) / 2
landing[:2] = np.clip(landing[:2], table_pose.center[:2] - margin, table_pose.center[:2] + margin)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('blue plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('blue plate')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.031, -0.096])
margin = (table_pose.span[:2] - item_pose.span[:2]) / 2
landing[:2] = np.clip(landing[:2], table_pose.center[:2] - margin, table_pose.center[:2] + margin)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
