# Grasp the plush object
sample_grasp_pose("plush_object")

# Lift the plush object
goto_pose(plush_object_position, plush_object_quaternion, z_approach=0.1)

# Place the plush object vertically
goto_pose(plush_object_position + np.array([0, 0, 0.1]), plush_object_quaternion, z_approach=0.0)
