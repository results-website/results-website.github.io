# Grasp the white plastic piece on the table
sample_grasp_pose("white_plastic_piece")

# Lift the white plastic piece from the table
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Grasp the white plastic base
sample_grasp_pose("white_plastic_base")

# Lift the white plastic base from the table
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Grasp the white plastic leg
sample_grasp_pose("white_plastic_leg")

# Lift the white plastic leg from the table
goto_pose(position, quaternion_wxyz, z_approach=0.0)
