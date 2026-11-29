# Grasp the pink lego brick
sample_grasp_pose("pink_lego")

# Grasp the green lego brick
sample_grasp_pose("green_lego")

# Grasp the yellow lego brick
sample_grasp_pose("yellow_lego")

# Grasp the white lego brick
sample_grasp_pose("white_lego")

# Stack the pink lego brick on top of the green lego brick
goto_pose(pink_lego_position, pink_lego_quaternion, z_approach=0.0)
close_gripper()

# Stack the yellow lego brick on top of the pink lego brick
goto_pose(yellow_lego_position, yellow_lego_quaternion, z_approach=0.0)
close_gripper()

# Stack the white lego brick on top of the yellow lego brick
goto_pose(white_lego_position, white_lego_quaternion, z_approach=0.0)
close_gripper()
