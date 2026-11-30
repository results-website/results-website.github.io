import numpy as np

up = np.array([0., 0., 1.])

item_pose = get_object_pose('wipe', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('wipe')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

surface_pose = get_object_pose('phone', return_bbox_extent=True)
# Bind right and far to the observed face in the robot workspace.
normal_index = np.argmin(surface_pose.size)
plane_a = (normal_index + 1) % 3
plane_b = (normal_index + 2) % 3
if abs(surface_pose.axes[1, plane_a]) < abs(surface_pose.axes[1, plane_b]):
    plane_a, plane_b = plane_b, plane_a
width = surface_pose.axes[:, plane_a] * surface_pose.size[plane_a]
depth = surface_pose.axes[:, plane_b] * surface_pose.size[plane_b]
width = -width if width[1] > 0 else width
depth = -depth if depth[0] < 0 else depth
normal = surface_pose.axes[:, normal_index]
normal = -normal if normal[2] < 0 else normal
near_left = surface_pose.center + normal * surface_pose.size[normal_index] / 2 - (width + depth) / 2
# Put the underside of the tool on the face.
contact_offset = grip_offset + normal * (np.dot(np.abs(item_pose.axes.T @ normal), item_pose.size) / 2)
start = near_left + 0 * width + 0 * depth
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(start + contact_offset, grip_quat, z_approach=0.065)
turning_points = [(0.9, 0.6), (0.4, 0.2), (0.7, 0.3)]
for from_left, from_near in turning_points:
    grip_xyz = near_left + from_left * width + from_near * depth + contact_offset
    goto_pose(grip_xyz, grip_quat)

# The clip ends while this hand still holds the part.
