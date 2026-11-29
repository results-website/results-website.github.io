# Assemble the shade onto the lamp
# The right hand picks up the lamp shade and places it on the lamp base

p_shade, q_shade = sample_grasp_pose("shade")
goto_pose(p_shade, q_shade, z_approach=0.06)
close_gripper()

p_lamp, q_lamp = sample_grasp_pose("lamp")
goto_pose(p_lamp, q_lamp, z_approach=0.06)
open_gripper()  # release the shade onto the lamp
