# Grasp the white cross-shaped object
sample_grasp_pose("cross_object")

# Move the gripper to the position of the round table
goto_pose(round_table_position, round_table_quaternion)

# Close the gripper to pick up the round table
close_gripper()

# Move the gripper to the position of the wooden table
goto_pose(wooden_table_position, wooden_table_quaternion)

# Open the gripper to place the round table on the wooden table
open_gripper()
