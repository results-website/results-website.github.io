import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
puppy_plush = "pink puppy plush"
red_plate = "red plate"
purple_scoop = "purple scoop"

# Step 1: Move to the red plate and grasp the pink puppy plush
p, q = sample_grasp_pose(puppy_plush)
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Step 2: Move the pink puppy plush to the purple scoop
p_scoop, q_scoop = sample_grasp_pose(purple_scoop)
open_gripper()
goto_pose(p_scoop, q_scoop, z_approach=0.06)
close_gripper()

# Step 3: Place the pink puppy plush into the purple scoop
open_gripper()
goto_pose(p_scoop, q_scoop, z_approach=0.06)
close_gripper()
