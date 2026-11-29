# Sample grasp pose for the red screwdriver
screwdriver_pose = sample_grasp_pose("red_screwdriver")

# Move to the screwdriver's position
goto_pose(screwdriver_pose[0], screwdriver_pose[1])

# Grasp the red screwdriver
close_gripper()

# Sample grasp pose for the baking tray
tray_pose = sample_grasp_pose("baking_tray")

# Move to the baking tray's position
goto_pose(tray_pose[0], tray_pose[1])

# Place the red screwdriver on the baking tray
open_gripper()
