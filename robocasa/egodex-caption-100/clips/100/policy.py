import numpy as np

up = np.array([0., 0., 1.])

brace_center = get_object_pose('stack').center
brace_xyz, brace_quat = sample_grasp_pose('stack', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('top cup on the stack', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('top cup on the stack', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([0.029, -0.019])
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

brace_center = get_object_pose('stack').center

item_pose = get_object_pose('top cup on the stack', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('top cup on the stack', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.028, -0.181])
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
