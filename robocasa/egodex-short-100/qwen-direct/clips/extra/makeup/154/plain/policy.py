# Grasp the makeup brush
sample_grasp_pose("makeup_brush_1")

# Apply makeup to the doll's face
goto_pose(doll_face_pose, doll_face_quat)
close_gripper()

# Grasp the second makeup brush
sample_grasp_pose("makeup_brush_2")

# Apply makeup to the doll's face
goto_pose(doll_face_pose, doll_face_quat)
close_gripper()

# Grasp the third makeup brush
sample_grasp_pose("makeup_brush_3")

# Apply makeup to the doll's face
goto_pose(doll_face_pose, doll_face_quat)
close_gripper()

# Grasp the perfume bottle
sample_grasp_pose("perfume_bottle")

# Apply perfume to the doll's face
goto_pose(doll_face_pose, doll_face_quat)
close_gripper()

# Grasp the eyeshadow palette
sample_grasp_pose("eyeshadow_palette")

# Apply eyeshadow to the doll's face
goto_pose(doll_face_pose, doll_face_quat)
close_gripper()

# Grasp the lipstick
sample_grasp_pose("lipstick")

# Apply lipstick to the doll's lips
goto_pose(doll_lips_pose, doll_lips_quat)
close_gripper()
