import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
cup = "cup"
tray = "tray"
scooper = "scooper"

# Step 1: Move to the cup and grasp it
p_cup, q_cup = sample_grasp_pose(cup)
goto_pose(p_cup, q_cup, z_approach=0.06)
close_gripper()

# Step 2: Move the cup to the tray and dump the ice cubes
p_tray, q_tray = get_object_pose(tray)
p_dump = p_tray + np.array([0.0, 0.0, 0.06])
goto_pose(p_dump, q_tray, z_approach=0.06)
open_gripper()

# Step 3: Move to the scooper and grasp it
p_scooper, q_scooper = sample_grasp_pose(scooper)
goto_pose(p_scooper, q_scooper, z_approach=0.06)
close_gripper()

# Step 4: Move the scooper to the tray and scoop the ice cubes
p_scoop = p_tray + np.array([0.0, 0.0, 0.06])
goto_pose(p_scoop, q_scooper, z_approach=0.06)
open_gripper()

# Step 5: Move the scooper to the cup and dump the ice cubes
p_dump_scooper = p_cup + np.array([0.0, 0.0, 0.06])
goto_pose(p_dump_scooper, q_scooper, z_approach=0.06)
open_gripper()

# Step 6: Move the scooper back to the tray and dump the ice cubes
p_dump_scooper_tray = p_tray + np.array([0.0, 0.0, 0.06])
goto_pose(p_dump_scooper_tray, q_scooper, z_approach=0.06)
open_gripper()
