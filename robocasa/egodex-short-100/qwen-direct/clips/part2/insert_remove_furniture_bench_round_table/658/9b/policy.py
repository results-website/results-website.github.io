import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
table = "round table"
wooden_table = "wooden table"

# Sample grasp pose for the round table
p_table, q_table = sample_grasp_pose(table)

# Move the gripper to the grasp pose
goto_pose(p_table, q_table, z_approach=0.06)

# Close the gripper to grasp the round table
close_gripper()

# Get the pose of the round table
p_table, q_table, extent = get_object_pose(table, return_bbox_extent=True)

# Move the round table to a new position on the wooden table
new_position = p_table + np.array([0.1, 0.1, 0.0])  # Adjust as needed
new_quaternion = q_table

goto_pose(new_position, new_quaternion, z_approach=0.06)

# Open the gripper to release the round table
open_gripper()
