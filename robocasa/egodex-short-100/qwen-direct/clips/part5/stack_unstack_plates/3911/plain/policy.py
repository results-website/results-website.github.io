# Place the first plate (yellow) on the table
goto_pose(yellow_plate_pose, yellow_plate_quat, z_approach=0.1)
close_gripper()
# Place the second plate (red) on the table next to the first plate
goto_pose(red_plate_pose, red_plate_quat, z_approach=0.1)
close_gripper()
# Place the third plate (green) on the table next to the second plate
goto_pose(green_plate_pose, green_plate_quat, z_approach=0.1)
close_gripper()
# Place the fourth plate (blue) on the table next to the third plate
goto_pose(blue_plate_pose, blue_plate_quat, z_approach=0.1)
close_gripper()
