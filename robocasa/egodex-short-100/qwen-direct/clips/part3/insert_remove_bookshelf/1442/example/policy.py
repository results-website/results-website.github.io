# Place books on the table in the order shown in the video
p1, q1 = sample_grasp_pose("book1")  # Grasp the first book
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

p2, q2 = sample_grasp_pose("book2")  # Grasp the second book
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

p3, q3 = sample_grasp_pose("book3")  # Grasp the third book
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Place the books on the table in the order shown in the video
goto_pose(p1, q1, z_approach=0.06)
open_gripper()

goto_pose(p2, q2, z_approach=0.06)
open_gripper()

goto_pose(p3, q3, z_approach=0.06)
open_gripper()
