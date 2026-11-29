import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
lamp_base = "lamp_base"
lamp_shade = "lamp_shade"

# Sample grasp pose for the lamp shade
p_shade, q_shade = sample_grasp_pose(lamp_shade)

# Move to the grasp pose of the lamp shade
goto_pose(p_shade, q_shade, z_approach=0.06)

# Close the gripper to grasp the lamp shade
close_gripper()

# Get the pose of the lamp base
p_base, q_base, _ = get_object_pose(lamp_base, return_bbox_extent=True)

# Calculate the target position above the lamp base
target_position = p_base + np.array([0, 0, 0.06])

# Move to the target position above the lamp base
goto_pose(target_position, q_base, z_approach=0.06)

# Open the gripper to release the lamp shade
open_gripper()

# Move to the grasp pose of the lamp base
p_base_grasp, q_base_grasp = sample_grasp_pose(lamp_base)
goto_pose(p_base_grasp, q_base_grasp, z_approach=0.06)

# Close the gripper to grasp the lamp base
close_gripper()

# Move to the target position above the lamp base again
goto_pose(target_position, q_base, z_approach=0.06)

# Open the gripper to release the lamp shade onto the lamp base
open_gripper()
