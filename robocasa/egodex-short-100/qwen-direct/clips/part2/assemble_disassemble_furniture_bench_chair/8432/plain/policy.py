# Grasp the white rectangular piece
sample_grasp_pose("white_rectangular_piece")

# Move to the position of the white rectangular piece
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Close the gripper to grasp the white rectangular piece
close_gripper()

# Move to the position of the white cylindrical piece
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Close the gripper to grasp the white cylindrical piece
close_gripper()

# Move to the position of the white rectangular piece
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Open the gripper to release the white rectangular piece
open_gripper()

# Move to the position of the white cylindrical piece
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Open the gripper to release the white cylindrical piece
open_gripper()
