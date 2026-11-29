import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
box = "box"
lid = "lid"

# Sample grasp pose for the lid
p_lid, q_lid = sample_grasp_pose(lid)

# Move to the grasp pose of the lid
goto_pose(p_lid, q_lid, z_approach=0.06)

# Close the gripper to grasp the lid
close_gripper()

# Get the pose of the box
p_box, q_box, _ = get_object_pose(box, return_bbox_extent=True)

# Calculate the target pose above the box
target_pose = p_box + np.array([0, 0, 0.06])
target_quat = q_box

# Move to the target pose above the box
goto_pose(target_pose, target_quat, z_approach=0.06)

# Open the gripper to place the lid on the box
open_gripper()
