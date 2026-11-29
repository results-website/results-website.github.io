import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
bottle = "Gatorade bottle"
cap = "cap"

# Step 1: Grasp the bottle
p_bottle, q_bottle = sample_grasp_pose(bottle)
goto_pose(p_bottle, q_bottle, z_approach=0.06)
close_gripper()

# Step 2: Move the bottle to a position where the cap can be unscrewed
# Assuming the cap is on top of the bottle, we need to rotate the bottle
# For simplicity, let's assume we can directly unscrew the cap by rotating the bottle
# This is an approximation since the actual rotation might be more complex

# Step 3: Unscrew the cap
# We will approximate this by moving the bottle in a circular motion around its axis
# This is a simplified version of unscrewing
for _ in range(3):  # Perform a few rotations to simulate unscrewing
    p_bottle, q_bottle = sample_grasp_pose(bottle)
    goto_pose(p_bottle, q_bottle, z_approach=0.06)
    close_gripper()
    # Simulate rotation by changing the quaternion slightly
    rot = R.from_euler('z', np.pi/2)  # Rotate 90 degrees around the z-axis
    q_bottle = rot.as_quat(scalar_first=True)
    goto_pose(p_bottle, q_bottle, z_approach=0.06)
    open_gripper()

# Step 4: Place the cap on the table
p_cap, q_cap = sample_grasp_pose(cap)
goto_pose(p_cap, q_cap, z_approach=0.06)
close_gripper()
# Move the cap to the table
p_table, q_table = sample_grasp_pose("table")
goto_pose(p_table, q_table, z_approach=0.06)
open_gripper()
