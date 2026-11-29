# Assemble a furniture bench stool by placing the shade on top of the base
p_base, q_base = sample_grasp_pose("base")
p_shade, q_shade = sample_grasp_pose("shade")
open_gripper()
goto_pose(p_base, q_base, z_approach=0.06)
close_gripper()
goto_pose(p_shade, q_shade, z_approach=0.06)
close_gripper()  # shade is now held
goto_pose(p_base, q_base, z_approach=0.06)
open_gripper()  # release shade onto base
goto_pose(p_shade, q_shade, z_approach=0.06)
close_gripper()  # shade is now held again
goto_pose(p_base, q_base, z_approach=0.06)
open_gripper()  # release shade onto base again
