import numpy as np

up = np.array([0., 0., 1.])

item_pose = get_object_pose('green utensil', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('green utensil')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('container', return_bbox_extent=True)
landing = goal_pose.center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (item_pose.span[2] - goal_pose.span[2]) / 2 + 0.004
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('red utensil', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('red utensil')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('container', return_bbox_extent=True)
landing = goal_pose.center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (item_pose.span[2] - goal_pose.span[2]) / 2 + 0.004
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('red utensil', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('red utensil')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('container', return_bbox_extent=True)
landing = goal_pose.center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (item_pose.span[2] - goal_pose.span[2]) / 2 + 0.004
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
