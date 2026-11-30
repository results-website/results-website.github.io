import numpy as np

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

item_pose = get_object_pose('black usb cable', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('black usb cable', arm_name='arm0')
goto_pose_arm0(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm0()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('opening for black usb cable on hub', return_bbox_extent=True)
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_pose.size)
if fitting_pose.size[thin] >= 0.85 * max(fitting_pose.size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_pose.axes[:, thin]
outward = item_pose.center - fitting_pose.center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_pose.axes.T @ axis), item_pose.size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_pose.center + axis * (part_length / 2 + fitting_pose.size[thin] / 2) + grip_offset
goto_pose_arm0(grip_xyz + 0.065 * up, grip_quat)
goto_pose_arm0(entry + 0.04 * axis, grip_quat)
goto_pose_arm0(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose_arm0(grip_xyz, grip_quat)

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.036, 0.108])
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

item_pose = get_object_pose('white usb cable', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('white usb cable', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.004, -0.134])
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
