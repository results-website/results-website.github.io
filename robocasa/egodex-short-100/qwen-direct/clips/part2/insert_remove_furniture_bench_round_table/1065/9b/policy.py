import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the object names
round_table = "round_table"
wooden_table = "wooden_table"

# Sample grasp pose for the round table
p_round_table, q_round_table = sample_grasp_pose(round_table)

# Move to the grasp pose of the round table
goto_pose(p_round_table, q_round_table, z_approach=0.06)

# Close the gripper to grasp the round table
close_gripper()

# Get the pose of the round table
p_round_table, q_round_table, extent = get_object_pose(round_table, return_bbox_extent=True)

# Move the round table to a new position
new_position = p_round_table + np.array([0.1, 0.0, 0.0])  # Adjust as needed
new_quaternion = q_round_table

goto_pose(new_position, new_quaternion, z_approach=0.06)

# Open the gripper to release the round table
open_gripper()
