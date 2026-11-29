import numpy as np
from scipy.spatial.transform import Rotation

up = np.array([0., 0., 1.])

# Save the landmark before moving the first item.
original_stack_center, original_stack_quat, original_stack_size = get_object_pose('green plate', return_bbox_extent=True)
original_stack_axes = Rotation.from_quat(np.roll(original_stack_quat, -1)).as_matrix()
original_stack_span = np.abs(original_stack_axes) @ original_stack_size

table_center, table_quat, table_size = get_object_pose('tabletop', return_bbox_extent=True)
table_axes = Rotation.from_quat(np.roll(table_quat, -1)).as_matrix()
table_span = np.abs(table_axes) @ table_size
table_z = table_center[2] + table_span[2] / 2

placements = [('green plate', 'right'), ('blue plate', 'left'), ('yellow plate', 'near')]
side_offsets = {'right': [0, -1], 'left': [0, 1], 'near': [-1, 0]}
for item, side in placements:
    item_center, item_quat, item_size = get_object_pose(item, return_bbox_extent=True)
    item_axes = Rotation.from_quat(np.roll(item_quat, -1)).as_matrix()
    item_span = np.abs(item_axes) @ item_size
    grip_xyz, grip_quat = sample_grasp_pose(item)
    goto_pose(grip_xyz, grip_quat, z_approach=0.065)
    close_gripper()
    grip_offset = grip_xyz - item_center
    landing = original_stack_center.copy()
    landing[:2] += np.array(side_offsets[side]) * ((original_stack_span[:2] + item_span[:2]) / 2 + 0.025)
    landing[2] = table_z + item_span[2] / 2
    release_xyz = landing + grip_offset
    transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
    goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
    goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
    goto_pose(release_xyz, grip_quat)
    open_gripper()
    goto_pose(release_xyz + 0.065 * up, grip_quat)
