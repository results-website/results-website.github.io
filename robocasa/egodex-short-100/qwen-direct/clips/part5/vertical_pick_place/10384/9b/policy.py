import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the object and landmark names
object_name = "plush object"
landmark_name = "wooden table"

# Sample grasp pose for the plush object
p, q = sample_grasp_pose(object_name)

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the object
close_gripper()

# Get the pose of the wooden table
table_pose, _, _ = get_object_pose(landmark_name, return_bbox_extent=True)

# Calculate the target pose above the table
target_pose = table_pose + np.array([0, 0, 0.06])

# Move to the target pose
goto_pose(target_pose, q, z_approach=0.06)

# Open the gripper to release the object
open_gripper()
