# Grasp the round table
sample_grasp_pose("round_table")

# Lift the round table
goto_pose(round_table_position + np.array([0, 0, 0.1]), round_table_quaternion)

# Move the round table away from the wooden table
goto_pose(round_table_position + np.array([0.1, 0, 0]), round_table_quaternion)
