import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()

item_center, item_quat, item_size = get_object_pose('power cord', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('power cord')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('socket', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = item_center - fitting_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
# Put the leading end of the part at the opening, then advance by its visible thickness.
entry = fitting_center + axis * (part_length / 2 + fitting_size[thin] / 2) + grip_offset
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(entry + 0.04 * axis, grip_quat)
goto_pose(entry, grip_quat)
grip_xyz = entry - axis * fitting_size[thin]
goto_pose(grip_xyz, grip_quat)

open_gripper()
