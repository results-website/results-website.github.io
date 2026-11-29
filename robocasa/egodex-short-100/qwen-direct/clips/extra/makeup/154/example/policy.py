# Apply makeup to the doll using three makeup brushes, perfume, shadow, and lipstick
# The doll is sitting at a table with a blue tablecloth and a pink background

# Grasp the doll's head to stabilize it for makeup application
p, q = sample_grasp_pose("doll_head")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Pick up the first makeup brush
p, q = sample_grasp_pose("makeup_brush_1")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Apply makeup to the doll's face using the first brush
# (This action is not explicitly shown in the video, but implied by the context)
# The robot would move the brush to the doll's face and apply makeup

# Pick up the second makeup brush
p, q = sample_grasp_pose("makeup_brush_2")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Apply makeup to the doll's face using the second brush
# (This action is not explicitly shown in the video, but implied by the context)
# The robot would move the brush to the doll's face and apply makeup

# Pick up the third makeup brush
p, q = sample_grasp_pose("makeup_brush_3")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Apply makeup to the doll's face using the third brush
# (This action is not explicitly shown in the video, but implied by the context)
# The robot would move the brush to the doll's face and apply makeup

# Pick up the perfume bottle
p, q = sample_grasp_pose("perfume_bottle")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Apply perfume to the doll's face
# (This action is not explicitly shown in the video, but implied by the context)
# The robot would move the perfume bottle to the doll's face and spray perfume

# Pick up the shadow palette
p, q = sample_grasp_pose("shadow_palette")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Apply shadow to the doll's face
# (This action is not explicitly shown in the video, but implied by the context)
# The robot would move the shadow palette to the doll's face and apply shadow

# Pick up the lipstick
p, q = sample_grasp_pose("lipstick")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Apply lipstick to the doll's lips
# (This action is not explicitly shown in the video, but implied by the context)
# The robot would move the lipstick to the doll's lips and apply lipstick

# Release the doll's head
open_gripper()
