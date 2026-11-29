# Grasp the small white drawer piece
sample_grasp_pose("small_drawer_piece")

# Move to the large white drawer piece
goto_pose("large_drawer_piece_position", "large_drawer_piece_quaternion")

# Grasp the large white drawer piece
sample_grasp_pose("large_drawer_piece")

# Align and attach the small drawer piece to the large drawer piece
goto_pose("attachment_position", "attachment_quaternion")
close_gripper()
