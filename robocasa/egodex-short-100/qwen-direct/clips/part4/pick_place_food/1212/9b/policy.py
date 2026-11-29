import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
basket = "basket"
plate = "plate"
food_item = "food item"

# Sample grasp pose for the food item in the basket
p_grasp, q_grasp = sample_grasp_pose(food_item)

# Move to the grasp pose
goto_pose(p_grasp, q_grasp, z_approach=0.06)

# Close the gripper to grasp the food item
close_gripper()

# Get the pose of the plate
p_plate, q_plate, _ = get_object_pose(plate, return_bbox_extent=True)

# Move to the plate's position
p_plate_target = p_plate + np.array([0, 0, 0.06])
goto_pose(p_plate_target, q_plate, z_approach=0.06)

# Open the gripper to place the food item on the plate
open_gripper()
