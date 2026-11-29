import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
green_dice = "green dice"
blue_plate = "blue plate"

# Sample grasp pose for the green dice
p_dice, q_dice = sample_grasp_pose(green_dice)

# Move to the grasp pose of the green dice
goto_pose(p_dice, q_dice, z_approach=0.06)

# Close the gripper to grasp the green dice
close_gripper()

# Get the pose of the blue plate
p_plate, q_plate, _ = get_object_pose(blue_plate, return_bbox_extent=True)

# Calculate the target position above the blue plate
target_position = p_plate + np.array([0, 0, 0.06])

# Move to the target position above the blue plate
goto_pose(target_position, q_plate, z_approach=0.0)

# Open the gripper to release the green dice
open_gripper()
