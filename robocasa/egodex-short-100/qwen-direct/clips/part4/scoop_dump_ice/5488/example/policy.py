p_tray, q_tray = get_object_pose("tray")
p_cup, q_cup = get_object_pose("cup")
p_scooper, q_scooper = get_object_pose("scooper")

# Move to the tray to scoop ice cubes
goto_pose(p_tray, q_tray, z_approach=0.06)
close_gripper()

# Move to the cup to pour the ice cubes
goto_pose(p_cup, q_cup, z_approach=0.06)
open_gripper()
