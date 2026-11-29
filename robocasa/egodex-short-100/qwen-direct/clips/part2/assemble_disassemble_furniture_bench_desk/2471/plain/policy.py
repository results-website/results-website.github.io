# Grasp the white plastic table stand
sample_grasp_pose("white_table_stand")

# Disassemble the table stand by removing the top part
# This is approximated as opening the gripper to release the top part
open_gripper()

# Move to the position of the top part of the table stand
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Close the gripper to pick up the top part
close_gripper()

# Move to a new position to place the top part down
goto_pose(new_position, new_quaternion, z_approach=0.0)

# Release the top part
open_gripper()
