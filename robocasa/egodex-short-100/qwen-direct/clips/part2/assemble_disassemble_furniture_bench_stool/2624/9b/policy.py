import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
shade_object = "shade"
base_object = "base"

# Step 1: Grasp the shade object
p_shade, q_shade = sample_grasp_pose(shade_object)
open_gripper()
goto_pose(p_shade, q_shade, z_approach=0.06)
close_gripper()

# Step 2: Move the shade object away from the base
p_shade_new, q_shade_new = sample_grasp_pose(shade_object)
open_gripper()
goto_pose(p_shade_new, q_shade_new, z_approach=0.06)
close_gripper()

# Step 3: Place the shade object on the table
p_shade_final, q_shade_final = sample_grasp_pose(shade_object)
open_gripper()
goto_pose(p_shade_final, q_shade_final, z_approach=0.06)
close_gripper()

# Step 4: Move the base object to a new position
p_base, q_base = sample_grasp_pose(base_object)
open_gripper()
goto_pose(p_base, q_base, z_approach=0.06)
close_gripper()

# Step 5: Place the base object on the table
p_base_final, q_base_final = sample_grasp_pose(base_object)
open_gripper()
goto_pose(p_base_final, q_base_final, z_approach=0.06)
close_gripper()
