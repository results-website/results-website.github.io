import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
plate = "plate"
food_item = "food item"
basket = "basket"

# Sample grasp pose for the food item on the plate
p_food, q_food = sample_grasp_pose(food_item)

# Move to the food item's position
goto_pose(p_food, q_food, z_approach=0.06)

# Close the gripper to grasp the food item
close_gripper()

# Get the pose of the basket
p_basket, q_basket = sample_grasp_pose(basket)

# Move to the basket's position
goto_pose(p_basket, q_basket, z_approach=0.06)

# Open the gripper to place the food item in the basket
open_gripper()

# Move back to the plate's position
p_plate, q_plate = sample_grasp_pose(plate)
goto_pose(p_plate, q_plate, z_approach=0.06)

# Close the gripper to release the food item
close_gripper()
