# Stack the duck on top of another duck
p_duck, q_duck = sample_grasp_pose("duck")
p_box, q_box = sample_grasp_pose("box")
goto_pose(p_duck, q_duck, z_approach=0.06)
close_gripper()
goto_pose(p_box, q_box, z_approach=0.06)
open_gripper()
goto_pose(p_duck, q_duck, z_approach=0.06)
close_gripper()
