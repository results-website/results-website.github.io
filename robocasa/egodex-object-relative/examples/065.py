# Setup grasps for the observed work phase.
surface = get_object_pose('paper', return_bbox_extent=True)
working_point = get_object_pose('bristles of blue brush').center
grip_xyz, grip_quat = sample_grasp_pose('blue brush')
width = surface.axes[:, 0] * surface.size[0]
height = -surface.axes[:, 1] * surface.size[1]
normal = surface.axes[:, 2]
face_corner = surface.center + (normal * surface.size[2] - width - height) / 2
offset = grip_xyz - working_point
goto_pose(grip_xyz, grip_quat)
close_gripper()
stroke_start = face_corner + 0.087 * width + 0.6262 * height
sweep = -0.0065 * width - 0.0243 * height
advance = 0.0117 * width + 0.0324 * height
goto_pose(stroke_start + offset, grip_quat)
passes = 3
for index in range(passes):
    goto_pose(stroke_start + sweep + offset, grip_quat)
    if index + 1 < passes:
        stroke_start = stroke_start + advance
        goto_pose(stroke_start + offset, grip_quat)
