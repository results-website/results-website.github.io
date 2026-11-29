import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
round_table = "round_table"
cross_object = "cross_object"

# Sample grasp pose for the cross object
p_cross, q_cross = sample_grasp_pose(cross_object)

# Move to the grasp pose of the cross object
goto_pose(p_cross, q_cross, z_approach=0.06)

# Close the gripper to grasp the cross object
close_gripper()

# Get the pose of the round table
p_table, q_table, _ = get_object_pose(round_table, return_bbox_extent=True)

# Move to the pose of the round table
goto_pose(p_table, q_table, z_approach=0.06)

# Open the gripper to place the cross object on the round table
open_gripper()

# Move back to the initial position (optional, based on task requirements)
# goto_pose(p_cross, q_cross, z_approach=0.06)
