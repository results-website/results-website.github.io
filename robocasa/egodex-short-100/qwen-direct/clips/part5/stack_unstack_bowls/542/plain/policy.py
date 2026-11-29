# Grasp the orange bowl
sample_grasp_pose("orange_bowl")

# Stack the light blue bowl on top of the orange bowl
goto_pose("orange_bowl", "light_blue_bowl")
close_gripper()

# Stack the purple bowl on top of the light blue bowl
goto_pose("light_blue_bowl", "purple_bowl")
close_gripper()

# Stack the white bowl on top of the purple bowl
goto_pose("purple_bowl", "white_bowl")
close_gripper()
