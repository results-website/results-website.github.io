import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
brown_egg = "brown_egg"
yellow_bowl = "yellow_bowl"

# Sample grasp pose for the brown egg
p_egg, q_egg = sample_grasp_pose(brown_egg)

# Move to the grasp pose of the brown egg
goto_pose(p_egg, q_egg, z_approach=0.06)

# Close the gripper to grasp the brown egg
close_gripper()

# Get the pose of the yellow bowl
p_bowl, q_bowl, _ = get_object_pose(yellow_bowl, return_bbox_extent=True)

# Calculate the target position above the yellow bowl
target_position = p_bowl + np.array([0, 0, 0.06])

# Move to the target position above the yellow bowl
goto_pose(target_position, q_bowl, z_approach=0.0)

# Open the gripper to release the brown egg into the yellow bowl
open_gripper()
