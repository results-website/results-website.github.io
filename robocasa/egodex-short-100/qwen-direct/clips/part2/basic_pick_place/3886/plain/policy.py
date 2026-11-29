# Sample grasp pose for the green dice
green_dice_pose = sample_grasp_pose("green_dice")

# Move to the green dice pose
goto_pose(green_dice_pose[0], green_dice_pose[1])

# Close the gripper to grasp the green dice
close_gripper()

# Sample grasp pose for the blue plate
blue_plate_pose = sample_grasp_pose("blue_plate")

# Move to the blue plate pose
goto_pose(blue_plate_pose[0], blue_plate_pose[1])

# Open the gripper to place the green dice in the blue plate
open_gripper()
