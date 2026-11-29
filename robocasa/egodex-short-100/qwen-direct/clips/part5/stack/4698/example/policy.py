# Stack the block onto another block on a blue tablecloth with a pink background while sitting.
# The robot picks up the yellow block and places it on top of the red block.

p_yellow, q_yellow = sample_grasp_pose("yellow block")
goto_pose(p_yellow, q_yellow, z_approach=0.06)
close_gripper()

p_red, q_red = sample_grasp_pose("red block")
goto_pose(p_red, q_red, z_approach=0.06)
open_gripper()

# Move to the position above the red block to place the yellow block on top
goto_pose(p_red + np.array([0, 0, 0.05]), q_red, z_approach=0.06)
close_gripper()
