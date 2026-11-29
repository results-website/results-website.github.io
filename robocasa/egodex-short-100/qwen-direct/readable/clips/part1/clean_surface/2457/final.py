import numpy as np

up = np.array([0., 0., 1.])

# Robot setup: pick up the tool from rest before replaying the already-held interval.

item_pose = get_object_pose('cloth', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('cloth')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

surface_pose = get_object_pose('surface', return_bbox_extent=True)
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
start = near_left + 0.5 * width + 0.25 * depth
goto_pose(grip_xyz + 0.065 * up, grip_quat)
goto_pose(start + contact_offset, grip_quat, z_approach=0.065)
# Measured stroke turns in metres, along the width and depth from the starting region.
stroke_turns = [(0.13, -0.16), (0.11, 0.01), (0.15, -0.19), (0.11, 0.01), (0.15, -0.19), (0.11, 0.0), (0.15, -0.19), (0.09, 0.02), (0.14, -0.18), (-0.04, 0.07)]
scale = 1.0
for right_m, away_m in stroke_turns:
    for offset, length, fraction in [(right_m, np.linalg.norm(width), 0.5), (away_m, np.linalg.norm(depth), 0.25)]:
        if offset > 0:
            scale = min(scale, (1 - fraction) * length / offset)
        if offset < 0:
            scale = min(scale, fraction * length / -offset)
for right_m, away_m in stroke_turns:
    stroke_offset = right_m * width / np.linalg.norm(width) + away_m * depth / np.linalg.norm(depth)
    grip_xyz = start + scale * stroke_offset + contact_offset
    goto_pose(grip_xyz, grip_quat)

release_xyz = item_pose.center + grip_offset
transit_z = max(grip_xyz[2], release_xyz[2]) + 0.065
goto_pose(np.array([grip_xyz[0], grip_xyz[1], transit_z]), grip_quat)
goto_pose(np.array([release_xyz[0], release_xyz[1], transit_z]), grip_quat)
goto_pose(release_xyz, grip_quat)
open_gripper()
goto_pose(release_xyz + 0.065 * up, grip_quat)
