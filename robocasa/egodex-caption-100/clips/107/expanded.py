import numpy as np

up = np.array([0., 0., 1.])

row_pose = get_object_pose('rack', return_bbox_extent=True)
long_side = np.argmax(row_pose.size * (1 - np.abs(row_pose.axes[2])))
row_axis = row_pose.axes[:, long_side]
if -row_axis[1] < 0:
    row_axis = -row_axis
row_length = row_pose.size[long_side]

item_pose = get_object_pose('blue cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('blue cup')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('rack', return_bbox_extent=True)
landing = goal_pose.center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (item_pose.span[2] - goal_pose.span[2]) / 2 + 0.004
item_width = np.abs(row_axis @ item_pose.axes) @ item_pose.size
usable_length = row_length - item_width - 0.01
if usable_length <= 0:
    raise ValueError("The item is too wide for this row")
fraction_from_left = 0.0
landing += (fraction_from_left - 0.5) * usable_length * row_axis
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('green cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('green cup')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('rack', return_bbox_extent=True)
landing = goal_pose.center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (item_pose.span[2] - goal_pose.span[2]) / 2 + 0.004
item_width = np.abs(row_axis @ item_pose.axes) @ item_pose.size
usable_length = row_length - item_width - 0.01
if usable_length <= 0:
    raise ValueError("The item is too wide for this row")
fraction_from_left = 0.3333333333333333
landing += (fraction_from_left - 0.5) * usable_length * row_axis
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('yellow cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('yellow cup')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('rack', return_bbox_extent=True)
landing = goal_pose.center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (item_pose.span[2] - goal_pose.span[2]) / 2 + 0.004
item_width = np.abs(row_axis @ item_pose.axes) @ item_pose.size
usable_length = row_length - item_width - 0.01
if usable_length <= 0:
    raise ValueError("The item is too wide for this row")
fraction_from_left = 0.6666666666666666
landing += (fraction_from_left - 0.5) * usable_length * row_axis
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)

item_pose = get_object_pose('red cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('red cup')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('rack', return_bbox_extent=True)
landing = goal_pose.center.copy()
# Lower the item through the rim. The box gives an approximate interior.
landing[2] += (item_pose.span[2] - goal_pose.span[2]) / 2 + 0.004
item_width = np.abs(row_axis @ item_pose.axes) @ item_pose.size
usable_length = row_length - item_width - 0.01
if usable_length <= 0:
    raise ValueError("The item is too wide for this row")
fraction_from_left = 1.0
landing += (fraction_from_left - 0.5) * usable_length * row_axis
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
