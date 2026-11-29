# Disassemble the square table by removing the white blocks
p1, q1 = sample_grasp_pose("white block 1")
p2, q2 = sample_grasp_pose("white block 2")
p3, q3 = sample_grasp_pose("white block 3")
p4, q4 = sample_grasp_pose("white block 4")

# Grasp and remove each block
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()
goto_pose(p2, q2, z_approach=0.06)
close_gripper()
goto_pose(p3, q3, z_approach=0.06)
close_gripper()
goto_pose(p4, q4, z_approach=0.06)
close_gripper()
