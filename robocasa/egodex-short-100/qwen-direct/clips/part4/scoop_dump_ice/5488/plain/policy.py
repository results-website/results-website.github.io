# Grasp the purple scooper
sample_grasp_pose('scooper')

# Move the scooper to the ice tray
goto_pose(tray_pose, tray_quat)

# Scoop ice cubes from the tray
close_gripper()

# Move the scooper to the yellow cup
goto_pose(cup_pose, cup_quat)

# Release the ice cubes into the cup
open_gripper()
