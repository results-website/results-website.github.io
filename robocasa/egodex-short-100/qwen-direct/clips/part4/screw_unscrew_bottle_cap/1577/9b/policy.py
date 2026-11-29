import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
bottle = "coke_bottle"
cap = "coke_cap"

# Step 1: Grasp the cap
cap_pose = sample_grasp_pose(cap)
goto_pose(cap_pose[0], cap_pose[1], z_approach=0.06)
close_gripper()

# Step 2: Move the cap to the bottle
cap_pose = get_object_pose(cap)
goto_pose(cap_pose[0], cap_pose[1], z_approach=0.06)
close_gripper()

# Step 3: Unscrew the cap
# Assuming the cap is already aligned with the bottle for unscrewing
goto_pose(cap_pose[0], cap_pose[1], z_approach=0.06)
close_gripper()

# Step 4: Release the cap
open_gripper()

# Step 5: Move the cap away from the bottle
cap_pose = get_object_pose(cap)
goto_pose(cap_pose[0], cap_pose[1], z_approach=0.06)
open_gripper()
