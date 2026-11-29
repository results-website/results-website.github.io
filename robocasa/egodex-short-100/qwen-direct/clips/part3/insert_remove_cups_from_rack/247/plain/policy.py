# Grasp the red cup
sample_grasp_pose("red_cup")
# Lift the red cup
goto_pose(red_cup_position, red_cup_quaternion, z_approach=0.1)
# Move the red cup to a new location on the table
goto_pose(new_red_cup_position, new_red_cup_quaternion, z_approach=0.1)
# Place the red cup on the table
close_gripper()
# Repeat for the yellow cup
sample_grasp_pose("yellow_cup")
goto_pose(yellow_cup_position, yellow_cup_quaternion, z_approach=0.1)
goto_pose(new_yellow_cup_position, new_yellow_cup_quaternion, z_approach=0.1)
close_gripper()
# Repeat for the green cup
sample_grasp_pose("green_cup")
goto_pose(green_cup_position, green_cup_quaternion, z_approach=0.1)
goto_pose(new_green_cup_position, new_green_cup_quaternion, z_approach=0.1)
close_gripper()
# Repeat for the blue cup
sample_grasp_pose("blue_cup")
goto_pose(blue_cup_position, blue_cup_quaternion, z_approach=0.1)
goto_pose(new_blue_cup_position, new_blue_cup_quaternion, z_approach=0.1)
close_gripper()
