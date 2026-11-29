# Grasp the white cube drawer
sample_grasp_pose("drawer")

# Open the drawer
open_gripper()

# Pull the drawer out
goto_pose(drawer_pose, drawer_quat, z_approach=0.1)

# Release the drawer
close_gripper()
