# Grasp the white cross-shaped object on the round table
sample_grasp_pose("cross_object")

# Lift the cross-shaped object off the round table
goto_pose(position, quaternion_wxyz, z_approach=0.1)

# Place the cross-shaped object on the wooden table
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Grasp the round table
sample_grasp_pose("round_table")

# Lift the round table off the wooden table
goto_pose(position, quaternion_wxyz, z_approach=0.1)

# Place the round table on the wooden table
goto_pose(position, quaternion_wxyz, z_approach=0.0)
