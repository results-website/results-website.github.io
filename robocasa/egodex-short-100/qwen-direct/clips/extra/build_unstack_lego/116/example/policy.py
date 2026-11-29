# Build a tower by stacking lego bricks
p1, q1 = sample_grasp_pose("pink_lego")
p2, q2 = sample_grasp_pose("green_lego")
p3, q3 = sample_grasp_pose("yellow_lego")
p4, q4 = sample_grasp_pose("white_lego")

# Grasp the pink lego
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Stack the pink lego on the green lego
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Stack the yellow lego on top
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Stack the white lego on top
goto_pose(p4, q4, z_approach=0.06)
close_gripper()
