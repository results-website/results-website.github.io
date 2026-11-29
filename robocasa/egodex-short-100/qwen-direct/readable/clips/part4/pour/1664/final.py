import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

brace_center, _, _ = get_object_pose('cup')
brace_xyz, brace_quat = sample_grasp_pose('cup', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

# Robot setup: pick up the tool from rest before replaying the already-held interval.

item_center, item_quat, item_size = get_object_pose('bottle', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('bottle', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_center

cup_center, cup_quat, cup_size = get_object_pose('cup', return_bbox_extent=True)
cup_axes = Rotation.from_quat(np.roll(cup_quat, -1)).as_matrix()
cup_span = np.abs(cup_axes) @ cup_size
# Approximate the lip and opening by the tops of the two upright vessels.
lip_from_grip = up * item_span[2] / 2 - grip_offset
pivot = cup_center + up * (cup_span[2] / 2 + 0.045)
direction = cup_center - item_center
axis = np.cross(up, direction)
if np.linalg.norm(axis) < 0.001:
    raise ValueError("Cannot determine which way to tilt toward the receiver")
axis = axis / np.linalg.norm(axis)
upright = Rotation.from_quat(np.roll(grip_quat, -1))
goto_pose_arm1(grip_xyz + 0.065 * up, grip_quat)
goto_pose_arm1(pivot - lip_from_grip, grip_quat, z_approach=0.065)
tilt_angles = np.linspace(0, 70, 8)
tilt_angles = [*tilt_angles, *tilt_angles[-2::-1]]
for degrees in tilt_angles:
    tilt = Rotation.from_rotvec(axis * np.deg2rad(degrees))
    grip_xyz = pivot - tilt.apply(lip_from_grip)
    grip_quat = np.roll((tilt * upright).as_quat(), 1)
    goto_pose_arm1(grip_xyz, grip_quat)
grip_offset = tilt.apply(grip_offset)

release_xyz = item_center + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm1(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(release_xyz, grip_quat)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)

open_gripper_arm0()
