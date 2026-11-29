import numpy as np

up = np.array([0., 0., 1.])

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_pose = get_object_pose('power cord', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('socket', return_bbox_extent=True)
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
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_pose.size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()
