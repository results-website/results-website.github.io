import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

brace_center, _, _ = get_object_pose('left hand stabilizes white block')
brace_xyz, brace_quat = sample_grasp_pose('left hand stabilizes white block', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_center, item_quat, item_size = get_object_pose('white block', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('white block', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_center

fitting_center, fitting_quat, fitting_size = get_object_pose('white base', return_bbox_extent=True)
fitting_axes = Rotation.from_quat(np.roll(fitting_quat, -1)).as_matrix()
fitting_span = np.abs(fitting_axes) @ fitting_size
# Approximate the opening normal by the thin axis of its visible face.
thin = np.argmin(fitting_size)
if fitting_size[thin] >= 0.85 * max(fitting_size):
    raise ValueError("The visible fitting has no distinguishable approach axis")
axis = fitting_axes[:, thin]
outward = fitting_center - brace_center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_axes.T @ axis), item_size)
grip_xyz = grip_xyz + axis * (part_length + fitting_size[thin])
goto_pose_arm1(grip_xyz, grip_quat)

# The clip ends while this hand still holds the part.

open_gripper_arm0()
