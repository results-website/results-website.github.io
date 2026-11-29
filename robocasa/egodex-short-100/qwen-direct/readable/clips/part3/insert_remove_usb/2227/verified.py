import numpy as np

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

brace_center = get_object_pose('black power strip').center
brace_xyz, brace_quat = sample_grasp_pose('black power strip', arm_name='arm1')
goto_pose_arm1(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm1()

item_pose = get_object_pose('rigid connector of white usb cable', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('rigid connector of white usb cable', arm_name='arm0')
goto_pose_arm0(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm0()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('usb port on black power strip', return_bbox_extent=True)
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_pose.size)
if fitting_pose.size[thin] >= 0.85 * max(fitting_pose.size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_pose.axes[:, thin]
outward = fitting_pose.center - brace_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_pose.axes.T @ axis), item_pose.size)
grip_xyz = grip_xyz + axis * (part_length + fitting_pose.size[thin])
goto_pose_arm0(grip_xyz, grip_quat)

goal_pose = get_object_pose('black power strip', return_bbox_extent=True)
table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
side_xy = np.array([0, -1])  # right of the landmark
landing = goal_pose.center.copy()
landing[:2] += side_xy * ((goal_pose.span[:2] + item_pose.span[:2]) / 2 + 0.025)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm0(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm0(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm0(release_xyz, grip_quat)
open_gripper_arm0()
goto_pose_arm0(release_xyz + 0.065 * up, grip_quat)

open_gripper_arm1()
