# Grasp the yellow cup
cup_pose = sample_grasp_pose("cup")
goto_pose(cup_pose[0], cup_pose[1], z_approach=0.1)
close_gripper()

# Grasp the ice cube tray
tray_pose = sample_grasp_pose("tray")
goto_pose(tray_pose[0], tray_pose[1], z_approach=0.1)
close_gripper()

# Pick up the first ice cube
ice_cube_pose = sample_grasp_pose("ice_cube_1")
goto_pose(ice_cube_pose[0], ice_cube_pose[1], z_approach=0.1)
close_gripper()

# Place the ice cube in the cup
goto_pose(cup_pose[0], cup_pose[1], z_approach=0.1)
open_gripper()

# Pick up the second ice cube
ice_cube_pose = sample_grasp_pose("ice_cube_2")
goto_pose(ice_cube_pose[0], ice_cube_pose[1], z_approach=0.1)
close_gripper()

# Place the ice cube in the cup
goto_pose(cup_pose[0], cup_pose[1], z_approach=0.1)
open_gripper()

# Pick up the third ice cube
ice_cube_pose = sample_grasp_pose("ice_cube_3")
goto_pose(ice_cube_pose[0], ice_cube_pose[1], z_approach=0.1)
close_gripper()

# Place the ice cube in the cup
goto_pose(cup_pose[0], cup_pose[1], z_approach=0.1)
open_gripper()
