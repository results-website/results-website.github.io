import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

brace_center, _, _ = get_object_pose('white circular base')
brace_xyz, brace_quat = sample_grasp_pose('white circular base', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_center, item_quat, item_size = get_object_pose('white cross-shaped object', return_bbox_extent=True)
item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
item_span = np.abs(item_axes) @ item_size

grip_xyz, grip_quat = sample_grasp_pose('white cross-shaped object', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_center

pivot = item_center.copy()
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
grip_xyz = grip_xyz + axis * max(item_span[2], 0.025)
goto_pose_arm1(grip_xyz, grip_quat)

goal_center, goal_quat, goal_size = get_object_pose('white circular base', return_bbox_extent=True)
goal_axes = Rotation.from_quat(np.roll(goal_quat, -1)).as_matrix()
goal_span = np.abs(goal_axes) @ goal_size
table_center, table_quat, table_size = get_object_pose('tabletop', return_bbox_extent=True)
table_axes = Rotation.from_quat(np.roll(table_quat, -1)).as_matrix()
table_span = np.abs(table_axes) @ table_size
table_z = table_center[2] + table_span[2] / 2
side_xy = np.array([0, -1])  # right of the landmark
landing = goal_center.copy()
landing[:2] += side_xy * ((goal_span[:2] + item_span[:2]) / 2 + 0.025)
landing[2] = table_z + item_span[2] / 2
release_xyz = landing + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose_arm1(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose_arm1(release_xyz, grip_quat)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)

open_gripper_arm0()
