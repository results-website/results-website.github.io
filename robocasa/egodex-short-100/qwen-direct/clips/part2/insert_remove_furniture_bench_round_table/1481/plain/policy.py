# Grasp the white cross-shaped object
sample_grasp_pose("cross_object")

# Move the cross-shaped object towards the round table
goto_pose(round_table_pose, round_table_quat)

# Insert the cross-shaped object into the round table
close_gripper()
