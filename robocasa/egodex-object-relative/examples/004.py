# Setup grasps for the observed work phase.
support_xyz, support_quat = sample_grasp_pose('phone', arm_name='arm0')
goto_pose_arm0(support_xyz, support_quat)
close_gripper_arm0()
surface = get_object_pose('phone', return_bbox_extent=True)
working_point = get_object_pose('exposed wiping face of yellow cloth').center
grip_xyz, grip_quat = sample_grasp_pose('yellow cloth', arm_name='arm1')
width = surface.axes[:, 0] * surface.size[0]
height = -surface.axes[:, 1] * surface.size[1]
normal = surface.axes[:, 2]
face_corner = surface.center + (normal * surface.size[2] - width - height) / 2
offset = grip_xyz - working_point
goto_pose_arm1(grip_xyz, grip_quat)
close_gripper_arm1()
stroke_start = face_corner + 0.1207 * width + 0.6251 * height
sweep = 0.0951 * width - 0.5676 * height
advance = 0.1376 * width + 0.0243 * height
goto_pose_arm1(stroke_start + offset, grip_quat)
passes = 5
for index in range(passes):
    goto_pose_arm1(stroke_start + sweep + offset, grip_quat)
    if index + 1 < passes:
        stroke_start = stroke_start + advance
        goto_pose_arm1(stroke_start + offset, grip_quat)
