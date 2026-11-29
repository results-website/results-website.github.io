import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
yellow_die = "yellow die"
tub = "tub"

# Sample grasp pose for the yellow die
p_die, q_die = sample_grasp_pose(yellow_die)

# Move to the grasp pose of the yellow die
goto_pose(p_die, q_die, z_approach=0.06)

# Close the gripper to grasp the yellow die
close_gripper()

# Get the pose of the tub
p_tub, q_tub, _ = get_object_pose(tub, return_bbox_extent=True)

# Move to the pose of the tub
goto_pose(p_tub, q_tub, z_approach=0.06)

# Open the gripper to place the yellow die into the tub
open_gripper()
