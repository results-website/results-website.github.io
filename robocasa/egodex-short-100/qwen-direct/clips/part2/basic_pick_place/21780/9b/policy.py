import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
red_screwdriver = "red_screwdriver"
baking_tray = "baking_tray"

# Sample grasp pose for the red screwdriver
p_screwdriver, q_screwdriver = sample_grasp_pose(red_screwdriver)

# Move to the grasp pose of the red screwdriver
goto_pose(p_screwdriver, q_screwdriver, z_approach=0.06)

# Close the gripper to grasp the red screwdriver
close_gripper()

# Get the pose of the baking tray
p_tray, q_tray, _ = get_object_pose(baking_tray, return_bbox_extent=True)

# Move to the pose of the baking tray
goto_pose(p_tray, q_tray, z_approach=0.06)

# Open the gripper to place the red screwdriver on the baking tray
open_gripper()

# Move back to the initial position (optional, based on task requirements)
# goto_pose(p_screwdriver, q_screwdriver, z_approach=0.06)
