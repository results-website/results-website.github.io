# Grasp the leftmost vertical stack of blocks
sample_grasp_pose("left_stack")

# Lift the stack slightly
goto_pose(position, quaternion_wxyz, z_approach=0.1)

# Remove the stack from the base
open_gripper()

# Place the stack on the table
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Repeat for the rightmost stack
sample_grasp_pose("right_stack")
goto_pose(position, quaternion_wxyz, z_approach=0.1)
open_gripper()
goto_pose(position, quaternion_wxyz, z_approach=0.0)
