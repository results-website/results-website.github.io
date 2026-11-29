# Grasp the white cross-shaped object
sample_grasp_pose("cross_object")

# Move the gripper to the position of the white circular plate
goto_pose("plate_position", "plate_quaternion")

# Close the gripper to pick up the cross-shaped object
close_gripper()

# Move the gripper to the position of the wooden table
goto_pose("wooden_table_position", "wooden_table_quaternion")

# Open the gripper to place the cross-shaped object on the wooden table
open_gripper()
