import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
plushie = "plushie"
box = "box"

# Step 1: Move to the plushie and grasp it
p_plushie, q_plushie = sample_grasp_pose(plushie)
goto_pose(p_plushie, q_plushie, z_approach=0.06)
close_gripper()

# Step 2: Move to the box and place the plushie on top
p_box, q_box = sample_grasp_pose(box)
goto_pose(p_box, q_box, z_approach=0.06)
open_gripper()

# Step 3: Move back to the plushie and lift it
p_plushie, q_plushie = sample_grasp_pose(plushie)
goto_pose(p_plushie, q_plushie, z_approach=0.06)
close_gripper()

# Step 4: Move to the box and place the plushie on top
p_box, q_box = sample_grasp_pose(box)
goto_pose(p_box, q_box, z_approach=0.06)
open_gripper()
