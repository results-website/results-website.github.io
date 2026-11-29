import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
proud = "proud"
graycup = "graycup"

# Sample grasp poses for the objects
p_proud, q_proud = sample_grasp_pose(proud)
p_graycup, q_graycup = sample_grasp_pose(graycup)

# Move to the proud object
goto_pose(p_proud, q_proud, z_approach=0.06)
close_gripper()

# Move to the graycup object
goto_pose(p_graycup, q_graycup, z_approach=0.06)
open_gripper()

# Pour the contents from the proud into the graycup
# This step is simulated by moving the proud above the graycup and then back
p_pour = p_graycup + np.array([0, 0, 0.1])  # Position above the graycup
goto_pose(p_pour, q_proud, z_approach=0.0)
close_gripper()

# Move back to the original position of the proud
goto_pose(p_proud, q_proud, z_approach=0.06)
open_gripper()

# Move back to the original position of the graycup
goto_pose(p_graycup, q_graycup, z_approach=0.06)
close_gripper()
