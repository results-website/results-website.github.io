# Grasp the light blue bowl on the right and stack it on top of the teal bowl.
sample_grasp_pose("light_blue_bowl")
goto_pose(position, quaternion_wxyz, z_approach=0.0)
close_gripper()
# Grasp the orange bowl and stack it on top of the light blue bowl.
sample_grasp_pose("orange_bowl")
goto_pose(position, quaternion_wxyz, z_approach=0.0)
close_gripper()
# Grasp the light blue bowl on the left and stack it on top of the orange bowl.
sample_grasp_pose("light_blue_bowl_left")
goto_pose(position, quaternion_wxyz, z_approach=0.0)
close_gripper()
# Grasp the teal bowl and stack it on top of the light blue bowl.
sample_grasp_pose("teal_bowl")
goto_pose(position, quaternion_wxyz, z_approach=0.0)
close_gripper()
# Grasp the light blue bowl on the right and stack it on top of the teal bowl.
sample_grasp_pose("light_blue_bowl_right")
goto_pose(position, quaternion_wxyz, z_approach=0.0)
close_gripper()
