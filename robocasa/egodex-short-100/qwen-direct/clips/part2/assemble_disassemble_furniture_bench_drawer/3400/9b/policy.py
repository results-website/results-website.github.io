import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
drawer = "drawer"
table = "table"

# Sample grasp pose for the drawer
p_drawer, q_drawer = sample_grasp_pose(drawer)

# Move to the grasp pose
goto_pose(p_drawer, q_drawer, z_approach=0.06)

# Close the gripper to grasp the drawer
close_gripper()

# Get the pose of the drawer
p_drawer_new, q_drawer_new, _ = get_object_pose(drawer, return_bbox_extent=True)

# Move the drawer to a new position on the table
new_position = p_drawer_new + np.array([0.1, 0.0, 0.0])  # Adjust as needed
new_quaternion = q_drawer_new

goto_pose(new_position, new_quaternion, z_approach=0.06)

# Open the gripper to release the drawer
open_gripper()
