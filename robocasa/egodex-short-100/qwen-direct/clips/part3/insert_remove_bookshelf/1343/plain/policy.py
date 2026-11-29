# Grasp the top book on the bookshelf
sample_grasp_pose("book_on_shelf")

# Lift the book from the bookshelf
goto_pose(book_on_shelf_position, book_on_shelf_quaternion, z_approach=0.1)
close_gripper()

# Move the book to the table
goto_pose(table_position, table_quaternion, z_approach=0.1)

# Place the book on the table
open_gripper()
