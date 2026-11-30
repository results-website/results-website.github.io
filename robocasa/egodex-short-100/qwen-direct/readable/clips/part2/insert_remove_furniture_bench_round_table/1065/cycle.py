import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

brace_center = get_object_pose('white circular base').center
brace_xyz, brace_quat = sample_grasp_pose('white circular base', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('white cross-shaped object', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('white cross-shaped object', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

pivot = item_pose.center.copy()
axis = pivot - brace_center
if np.linalg.norm(axis) < 0.005:
    raise ValueError("Cannot locate the fastener axis relative to its housing")
axis = axis / np.linalg.norm(axis)
axis = -axis if axis[2] < 0 else axis
if axis[2] < 0.7:
    raise ValueError("This wrist-turn estimate assumes an upright fastener")
# Replay one measured wrist turn around the fastener center.
start_rotation = Rotation.from_quat(np.roll(grip_quat, -1))
radius = grip_xyz - pivot
for degrees in np.linspace(0, 26, 5):
    twist = Rotation.from_rotvec(axis * np.deg2rad(degrees))
    grip_xyz = pivot + twist.apply(radius)
    grip_quat = np.roll((twist * start_rotation).as_quat(), 1)
    goto_pose_arm1(grip_xyz, grip_quat)
grip_offset = twist.apply(grip_offset)
# Withdraw along the estimated axis after the observed turn.
grip_xyz = grip_xyz + axis * max(item_pose.span[2], 0.025)
goto_pose_arm1(grip_xyz, grip_quat)

goal_pose = get_object_pose('white circular base', return_bbox_extent=True)
table_pose = get_object_pose('tabletop', return_bbox_extent=True)
table_z = table_pose.center[2] + table_pose.span[2] / 2
side_xy = np.array([0, -1])  # right of the landmark
landing = goal_pose.center.copy()
landing[:2] += side_xy * ((goal_pose.span[:2] + item_pose.span[:2]) / 2 + 0.025)
landing[2] = table_z + item_pose.span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm1(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(release_xyz, grip_quat)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)

open_gripper_arm0()
