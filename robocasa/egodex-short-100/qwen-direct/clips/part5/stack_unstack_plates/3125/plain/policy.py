# Place the yellow plate on the table
goto_pose(yellow_plate_pose[0], yellow_plate_pose[1], z_approach=0.1)
close_gripper()
# Place the red plate on the table
goto_pose(red_plate_pose[0], red_plate_pose[1], z_approach=0.1)
close_gripper()
# Place the blue plate on the table
goto_pose(blue_plate_pose[0], blue_plate_pose[1], z_approach=0.1)
close_gripper()
# Place the green plate on the table
goto_pose(green_plate_pose[0], green_plate_pose[1], z_approach=0.1)
close_gripper()
