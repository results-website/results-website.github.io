import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
bread_slice = "bread_slice"
blue_bowl = "blue_bowl"

# Sample grasp pose for the bread slice
p_bread, q_bread = sample_grasp_pose(bread_slice)

# Move to the bread slice
goto_pose(p_bread, q_bread, z_approach=0.06)

# Close the gripper to grasp the bread slice
close_gripper()

# Get the pose of the blue bowl
p_bowl, q_bowl, _ = get_object_pose(blue_bowl, return_bbox_extent=True)

# Move to the blue bowl
goto_pose(p_bowl, q_bowl, z_approach=0.06)

# Open the gripper to place the bread slice into the bowl
open_gripper()

# Move back to the initial position
goto_pose(p_bread, q_bread, z_approach=0.06)
