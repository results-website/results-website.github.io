import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
donut = "brown donut"
tray = "baking tray"
bowl = "blue bowl"

# Sample grasp pose for the donut
p_donut, q_donut = sample_grasp_pose(donut)

# Move to the donut's position
goto_pose(p_donut, q_donut, z_approach=0.06)

# Close the gripper to grasp the donut
close_gripper()

# Get the pose of the bowl
p_bowl, q_bowl, _ = get_object_pose(bowl, return_bbox_extent=True)

# Move to the bowl's position
goto_pose(p_bowl, q_bowl, z_approach=0.06)

# Open the gripper to place the donut in the bowl
open_gripper()
