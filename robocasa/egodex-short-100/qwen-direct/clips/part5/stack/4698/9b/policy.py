import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
block1 = "block1"
block2 = "block2"

# Step 1: Move to the first block and grasp it
p1, q1 = sample_grasp_pose(block1)
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Step 2: Move the first block to the second block
p2, q2 = sample_grasp_pose(block2)
goto_pose(p2, q2, z_approach=0.06)
open_gripper()

# Step 3: Place the first block on top of the second block
p3, q3 = sample_grasp_pose(block1)
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Step 4: Release the first block on top of the second block
open_gripper()
