import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the object and landmark names
object_name = "plug"
landmark_name = "socket"

# Sample grasp pose for the plug
p, q = sample_grasp_pose(object_name)

# Move the robot to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the plug
close_gripper()

# Get the pose of the socket
landmark, _, extent = get_object_pose(landmark_name, return_bbox_extent=True)

# Calculate the target position above the socket
target_position = landmark + np.array([0, 0, 0.06])

# Move the robot to the target position above the socket
goto_pose(target_position, q, z_approach=0.0)

# Open the gripper to insert the plug into the socket
open_gripper()
