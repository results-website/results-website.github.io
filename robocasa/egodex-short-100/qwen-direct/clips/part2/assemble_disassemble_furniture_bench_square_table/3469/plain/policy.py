# Grasp the white rectangular object on the table
sample_grasp_pose("white_rectangular_object")

# Move the gripper to the position of the white rectangular object
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Close the gripper to grasp the object
close_gripper()

# Lift the object slightly
goto_pose(position + np.array([0, 0, 0.1]), quaternion_wxyz, z_approach=0.0)

# Move the object to a new location on the table
goto_pose(new_position, quaternion_wxyz, z_approach=0.0)

# Place the object down on the table
open_gripper()
