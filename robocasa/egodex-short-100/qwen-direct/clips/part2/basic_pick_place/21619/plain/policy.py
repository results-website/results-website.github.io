# Sample grasp pose for the black wheel
wheel_pose = sample_grasp_pose("black_wheel")

# Move to the black wheel's position
goto_pose(wheel_pose[0], wheel_pose[1])

# Close the gripper to pick up the black wheel
close_gripper()

# Sample grasp pose for the yellow plate
plate_pose = sample_grasp_pose("yellow_plate")

# Move to the yellow plate's position
goto_pose(plate_pose[0], plate_pose[1])

# Open the gripper to place the black wheel onto the yellow plate
open_gripper()
