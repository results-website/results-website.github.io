# Grasp the white rectangular piece on the right side of the chair frame.
sample_grasp_pose("white_rectangular_piece_right")

# Move the gripper to the center of the chair frame to attach the piece.
goto_pose(center_of_chair_frame, chair_frame_quaternion)

# Close the gripper to attach the piece to the chair frame.
close_gripper()

# Grasp the white rectangular piece on the left side of the chair frame.
sample_grasp_pose("white_rectangular_piece_left")

# Move the gripper to the center of the chair frame to attach the piece.
goto_pose(center_of_chair_frame, chair_frame_quaternion)

# Close the gripper to attach the piece to the chair frame.
close_gripper()
