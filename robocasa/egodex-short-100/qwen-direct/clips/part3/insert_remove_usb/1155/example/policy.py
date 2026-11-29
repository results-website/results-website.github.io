# Remove the white USB from the port
p, q = sample_grasp_pose("white USB")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Grasp the white USB
p, q = sample_grasp_pose("white USB")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Remove the white USB from the port
p, q = sample_grasp_pose("black USB port")
goto_pose(p, q, z_approach=0.06)
open_gripper()
