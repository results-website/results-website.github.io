# Setup grasps for the observed work phase.
surface = get_object_pose('paper', return_bbox_extent=True)
working_point = get_object_pose('bristles of brush').center
grip_xyz, grip_quat = sample_grasp_pose('brush')
width = surface.axes[:, 0] * surface.size[0]
height = -surface.axes[:, 1] * surface.size[1]
normal = surface.axes[:, 2]
face_corner = surface.center + (normal * surface.size[2] - width - height) / 2
offset = grip_xyz - working_point
goto_pose(grip_xyz, grip_quat)
close_gripper()
stroke_start = face_corner + 0.4004 * width + 0.1936 * height
sweep = -0.0404 * width + 0.0872 * height
goto_pose(stroke_start + offset, grip_quat)
passes = 1
for index in range(passes):
    goto_pose(stroke_start + sweep + offset, grip_quat)
    if index + 1 < passes:
        goto_pose(stroke_start + offset, grip_quat)
