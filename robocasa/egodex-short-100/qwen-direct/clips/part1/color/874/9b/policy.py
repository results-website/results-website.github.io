import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
crayon_box = "crayon_box"
crayon = "crayon"
coloring_page = "coloring_page"
table = "table"

# Step 1: Take the crayon out of the box
p_crayon, q_crayon = sample_grasp_pose(crayon)
open_gripper()
goto_pose(p_crayon, q_crayon, z_approach=0.06)
close_gripper()

# Step 2: Color on the coloring page
p_coloring_page, q_coloring_page = sample_grasp_pose(coloring_page)
open_gripper()
goto_pose(p_coloring_page, q_coloring_page, z_approach=0.06)
close_gripper()

# Step 3: Put the crayon on the table
p_table, q_table = sample_grasp_pose(table)
open_gripper()
goto_pose(p_table, q_table, z_approach=0.06)
close_gripper()
