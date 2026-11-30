import numpy as np

up = np.array([0., 0., 1.])

item_pose = get_object_pose('strawberry', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('strawberry')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('plate', return_bbox_extent=True)
landing = goal_pose.center.copy()
landing[2] += (goal_pose.span[2] + item_pose.span[2]) / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('apple', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('apple')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('plate', return_bbox_extent=True)
landing = goal_pose.center.copy()
landing[2] += (goal_pose.span[2] + item_pose.span[2]) / 2
release_xyz = landing + grip_offset
carry_vector = release_xyz - grip_xyz
carry_distance = np.linalg.norm(carry_vector[:2])
carry_apex = grip_xyz + 0.379 * carry_vector
entry_clearance = 0.01
measured_rise = 0.173 * carry_distance
peak_z = max(grip_xyz[2], release_xyz[2]) + measured_rise
carry_apex[2] = max(peak_z, release_xyz[2] + entry_clearance)
goto_pose(carry_apex, grip_quat)
goto_pose(release_xyz, grip_quat, z_approach=entry_clearance)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
