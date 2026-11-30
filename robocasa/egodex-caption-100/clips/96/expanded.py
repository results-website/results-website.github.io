import numpy as np

up = np.array([0., 0., 1.])

stack_pose = get_object_pose('green plate', return_bbox_extent=True)
# Save the stack center before lifting the top item.
corner = stack_pose.center.copy()
side_length = 1.2 * max(stack_pose.size)
# Initial heading from robot forward toward robot left.
heading = np.deg2rad(75)
edge = side_length * np.array([np.cos(heading), np.sin(heading)])

next_heading = heading + np.deg2rad(55)
next_edge = side_length * np.array([np.cos(next_heading), np.sin(next_heading)])

item_pose = get_object_pose('green plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('green plate')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
corner[:2] += edge
landing = corner.copy()
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
# The next two sides are parallel to the first two, in reverse.
edge, next_edge = next_edge, -edge

item_pose = get_object_pose('red plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('red plate')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
corner[:2] += edge
landing = corner.copy()
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
# The next two sides are parallel to the first two, in reverse.
edge, next_edge = next_edge, -edge

item_pose = get_object_pose('blue plate', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('blue plate')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
corner[:2] += edge
landing = corner.copy()
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
# The next two sides are parallel to the first two, in reverse.
edge, next_edge = next_edge, -edge
