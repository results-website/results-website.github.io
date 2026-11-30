import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

item_pose = get_object_pose('black cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('black cup', arm_name='arm0')
goto_pose_arm0(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm0()
grip_offset = grip_xyz - item_pose.center

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.067, 0.012])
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

brace_center = get_object_pose('black cup').center
brace_xyz, brace_quat = sample_grasp_pose('black cup', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('orange bottle', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('orange bottle', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

cup_pose = get_object_pose('black cup', return_bbox_extent=True)
# Approximate the lip and opening by the tops of the two upright vessels.
lip_from_grip = up * item_pose.span[2] / 2 - grip_offset
pivot = cup_pose.center + up * (cup_pose.span[2] / 2 + 0.045)
direction = cup_pose.center - item_pose.center
axis = np.cross(up, direction)
if np.linalg.norm(axis) < 0.001:
    raise ValueError("Cannot determine which way to tilt toward the receiver")
axis = axis / np.linalg.norm(axis)
upright = Rotation.from_quat(np.roll(grip_quat, -1))
goto_pose_arm1(grip_xyz + 0.065 * up, grip_quat)
goto_pose_arm1(pivot - lip_from_grip, grip_quat, z_approach=0.065)
observed_tilts = [0, 30, 0, 45]
tilt_angles = []
for i in range(1, len(observed_tilts)):
    tilt_angles = [*tilt_angles, *np.linspace(observed_tilts[i-1], observed_tilts[i], 8)]
for degrees in tilt_angles:
    tilt = Rotation.from_rotvec(axis * np.deg2rad(degrees))
    grip_xyz = pivot - tilt.apply(lip_from_grip)
    grip_quat = np.roll((tilt * upright).as_quat(), 1)
    goto_pose_arm1(grip_xyz, grip_quat)
grip_offset = tilt.apply(grip_offset)
tilted_span = np.abs(tilt.as_matrix() @ item_pose.axes) @ item_pose.size

table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
landing = item_pose.center.copy()
landing[:2] += np.array([-0.013, 0.02])
margin = (table_pose.span[:2] - tilted_span[:2]) / 2
landing[:2] = np.clip(landing[:2], table_pose.center[:2] - margin, table_pose.center[:2] + margin)
landing[2] = table_z + tilted_span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm1(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(release_xyz, grip_quat)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)
