import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
plate = "plate"
grapes = "grapes"
basket = "basket"

# Sample grasp pose for grapes
p_grapes, q_grapes = sample_grasp_pose(grapes)

# Move to the grasp pose of grapes
goto_pose(p_grapes, q_grapes, z_approach=0.06)

# Close the gripper to grasp the grapes
close_gripper()

# Get the pose of the basket
p_basket, q_basket = sample_grasp_pose(basket)

# Move to the basket's pose
goto_pose(p_basket, q_basket, z_approach=0.06)

# Open the gripper to place the grapes in the basket
open_gripper()

# Move back to the initial position
goto_pose(p_grapes, q_grapes, z_approach=0.06)
