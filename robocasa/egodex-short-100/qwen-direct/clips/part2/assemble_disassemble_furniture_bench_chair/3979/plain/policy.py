# Grasp the left leg of the chair
sample_grasp_pose('left_leg')

# Grasp the right leg of the chair
sample_grasp_pose('right_leg')

# Grasp the backrest of the chair
sample_grasp_pose('backrest')

# Grasp the seat of the chair
sample_grasp_pose('seat')

# Assemble the chair by attaching the legs to the seat
goto_pose(seat_position, seat_quaternion, z_approach=0.1)
close_gripper()

# Attach the backrest to the seat
goto_pose(backrest_position, backrest_quaternion, z_approach=0.1)
close_gripper()
