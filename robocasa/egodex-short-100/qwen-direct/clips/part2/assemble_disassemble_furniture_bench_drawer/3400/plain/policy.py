# Grasp the white cube on the blue tablecloth
sample_grasp_pose("white_cube")

# Disassemble the drawer by separating the two parts
# First part remains in place, second part is moved away
goto_pose(position, quaternion_wxyz, z_approach=0.0)
open_gripper()
goto_pose(position, quaternion_wxyz, z_approach=0.0)
close_gripper()
