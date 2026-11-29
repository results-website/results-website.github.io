import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
table = "table"
cross = "cross"

# Sample grasp pose for the cross
p_cross, q_cross = sample_grasp_pose(cross)

# Move to the grasp pose of the cross
goto_pose(p_cross, q_cross, z_approach=0.06)

# Close the gripper to grasp the cross
close_gripper()

# Get the pose of the table
p_table, q_table, _ = get_object_pose(table, return_bbox_extent=True)

# Move to the pose of the table
goto_pose(p_table, q_table, z_approach=0.06)

# Open the gripper to place the cross on the table
open_gripper()
