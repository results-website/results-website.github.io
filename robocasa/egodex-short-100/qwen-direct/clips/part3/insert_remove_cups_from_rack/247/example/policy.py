# Remove four cups from a dish rack on a green tablecloth
# The cups are stacked in a tower (red on top, then yellow, green, blue) and need to be removed one by one

# Grasp and remove the red cup from the top of the stack
p_red, q_red = sample_grasp_pose("red cup")
open_gripper()
goto_pose(p_red, q_red, z_approach=0.06)
close_gripper()

# Grasp and remove the yellow cup from the stack
p_yellow, q_yellow = sample_grasp_pose("yellow cup")
open_gripper()
goto_pose(p_yellow, q_yellow, z_approach=0.06)
close_gripper()

# Grasp and remove the green cup from the stack
p_green, q_green = sample_grasp_pose("green cup")
open_gripper()
goto_pose(p_green, q_green, z_approach=0.06)
close_gripper()

# Grasp and remove the blue cup from the stack
p_blue, q_blue = sample_grasp_pose("blue cup")
open_gripper()
goto_pose(p_blue, q_blue, z_approach=0.06)
close_gripper()
