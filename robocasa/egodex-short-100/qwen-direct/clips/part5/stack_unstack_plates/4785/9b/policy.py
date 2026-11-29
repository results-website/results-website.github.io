# Unstack four plates on a green tablecloth while sitting against a brown background.

# Sample grasp pose for the top plate (green)
p_green, q_green = sample_grasp_pose("green_plate")
open_gripper()
goto_pose(p_green, q_green, z_approach=0.06)
close_gripper()

# Move the green plate to the desired location
p_green_new, q_green_new = sample_grasp_pose("green_plate")
goto_pose(p_green_new, q_green_new, z_approach=0.06)
open_gripper()

# Sample grasp pose for the next plate (blue)
p_blue, q_blue = sample_grasp_pose("blue_plate")
goto_pose(p_blue, q_blue, z_approach=0.06)
close_gripper()

# Move the blue plate to the desired location
p_blue_new, q_blue_new = sample_grasp_pose("blue_plate")
goto_pose(p_blue_new, q_blue_new, z_approach=0.06)
open_gripper()

# Sample grasp pose for the next plate (yellow)
p_yellow, q_yellow = sample_grasp_pose("yellow_plate")
goto_pose(p_yellow, q_yellow, z_approach=0.06)
close_gripper()

# Move the yellow plate to the desired location
p_yellow_new, q_yellow_new = sample_grasp_pose("yellow_plate")
goto_pose(p_yellow_new, q_yellow_new, z_approach=0.06)
open_gripper()

# Sample grasp pose for the last plate (red)
p_red, q_red = sample_grasp_pose("red_plate")
goto_pose(p_red, q_red, z_approach=0.06)
close_gripper()

# Move the red plate to the desired location
p_red_new, q_red_new = sample_grasp_pose("red_plate")
goto_pose(p_red_new, q_red_new, z_approach=0.06)
open_gripper()
