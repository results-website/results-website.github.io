# Grasp the stack of books
sample_grasp_pose("books")

# Move to the left side of the table
goto_pose(table_left_pose, table_left_quat)

# Place the books on the table
close_gripper()

# Grasp the top book
sample_grasp_pose("top_book")

# Move to the right side of the table
goto_pose(table_right_pose, table_right_quat)

# Place the top book on the table
close_gripper()
