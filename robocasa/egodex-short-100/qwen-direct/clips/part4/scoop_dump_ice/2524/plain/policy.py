# Grasp the yellow cup
cup_pos, cup_quat = sample_grasp_pose("cup")
goto_pose(cup_pos, cup_quat)
close_gripper()

# Grasp the ice cube tray
tray_pos, tray_quat = sample_grasp_pose("tray")
goto_pose(tray_pos, tray_quat)
close_gripper()

# Pick up the first ice cube from the tray
ice_cube1_pos, ice_cube1_quat = sample_grasp_pose("ice_cube1")
goto_pose(ice_cube1_pos, ice_cube1_quat)
close_gripper()

# Place the ice cube into the cup
cup_pos, cup_quat = sample_grasp_pose("cup")
goto_pose(cup_pos, cup_quat)
open_gripper()

# Pick up the second ice cube from the tray
ice_cube2_pos, ice_cube2_quat = sample_grasp_pose("ice_cube2")
goto_pose(ice_cube2_pos, ice_cube2_quat)
close_gripper()

# Place the ice cube into the cup
cup_pos, cup_quat = sample_grasp_pose("cup")
goto_pose(cup_pos, cup_quat)
open_gripper()

# Pick up the third ice cube from the tray
ice_cube3_pos, ice_cube3_quat = sample_grasp_pose("ice_cube3")
goto_pose(ice_cube3_pos, ice_cube3_quat)
close_gripper()

# Place the ice cube into the cup
cup_pos, cup_quat = sample_grasp_pose("cup")
goto_pose(cup_pos, cup_quat)
open_gripper()
