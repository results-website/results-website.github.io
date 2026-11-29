# Grasp the small white box
sample_grasp_pose("small_box")

# Lift the small white box
goto_pose(position, quaternion_wxyz, z_approach=0.1)
close_gripper()

# Move to the yellow box
goto_pose(yellow_box_position, yellow_box_quaternion, z_approach=0.1)

# Place the small white box on top of the yellow box
goto_pose(yellow_box_position, yellow_box_quaternion, z_approach=0.0)
open_gripper()
