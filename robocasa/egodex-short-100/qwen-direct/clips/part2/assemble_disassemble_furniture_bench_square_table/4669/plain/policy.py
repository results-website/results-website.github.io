# Grasp the white object on the right side of the table
sample_grasp_pose("white_object_right")

# Move the gripper to the center of the table
goto_pose(table_center, table_center_quat)

# Close the gripper to pick up the object
close_gripper()

# Move the gripper to the position where the object should be placed
goto_pose(table_center, table_center_quat)

# Open the gripper to place the object
open_gripper()
