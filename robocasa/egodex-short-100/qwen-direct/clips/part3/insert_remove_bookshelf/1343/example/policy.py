# Sample program to remove a stack of three books from a bookshelf

# Grasp the top book on the stack
p, q = sample_grasp_pose("book_stack")
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Lift the book stack from the bookshelf
p, q = sample_grasp_pose("book_stack")
goto_pose(p, q, z_approach=0.06)
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Place the book stack on the table
p, q = sample_grasp_pose("book_stack")
goto_pose(p, q, z_approach=0.06)
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()
