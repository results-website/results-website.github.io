# Grasp the yellow cup
cup_pos, cup_quat = sample_grasp_pose("cup")
goto_pose(cup_pos, cup_quat)
close_gripper()

# Pour ice cubes from the cup into the tray
tray_pos, tray_quat = sample_grasp_pose("tray")
goto_pose(tray_pos, tray_quat, z_approach=0.1)
open_gripper()

# Grasp the purple scooper
scooper_pos, scooper_quat = sample_grasp_pose("scooper")
goto_pose(scooper_pos, scooper_quat)
close_gripper()

# Use the scooper to scoop ice cubes from the tray
tray_pos, tray_quat = sample_grasp_pose("tray")
goto_pose(tray_pos, tray_quat, z_approach=0.1)
open_gripper()
