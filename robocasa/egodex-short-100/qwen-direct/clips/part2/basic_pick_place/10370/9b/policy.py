import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
purple_block = "purple rectangle block"
pink_bowl = "pink bowl"

# Sample grasp pose for the purple block
p_block, q_block = sample_grasp_pose(purple_block)

# Move to the grasp pose of the purple block
goto_pose(p_block, q_block, z_approach=0.06)

# Close the gripper to grasp the purple block
close_gripper()

# Get the pose of the pink bowl
p_bowl, q_bowl, _ = get_object_pose(pink_bowl, return_bbox_extent=True)

# Move to the pose of the pink bowl
goto_pose(p_bowl, q_bowl, z_approach=0.06)

# Open the gripper to release the purple block into the bowl
open_gripper()

# Move back to the initial position
goto_pose(p_block, q_block, z_approach=0.06)
