import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
round_table = "round_table"
wooden_table = "wooden_table"

# Sample grasp pose for the round table
p_round_table, q_round_table = sample_grasp_pose(round_table)

# Move to the grasp pose of the round table
goto_pose(p_round_table, q_round_table, z_approach=0.06)

# Close the gripper to grasp the round table
close_gripper()

# Get the pose of the wooden table
p_wooden_table, q_wooden_table, _ = get_object_pose(wooden_table, return_bbox_extent=True)

# Calculate the target position above the wooden table
target_position = p_wooden_table + np.array([0, 0, 0.06])

# Move to the target position above the wooden table
goto_pose(target_position, q_wooden_table, z_approach=0.06)

# Open the gripper to release the round table
open_gripper()
