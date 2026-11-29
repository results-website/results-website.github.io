import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
utensils = ["yellow_spoon", "blue_spoon", "red_spoon", "green_spoon"]
container = "metal_container"

# Sample grasp pose for the first utensil
p, q = sample_grasp_pose("yellow_spoon")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the utensil
close_gripper()

# Get the pose of the container
container_pose, _, _ = get_object_pose(container, return_bbox_extent=True)

# Move to the container's position
goto_pose(container_pose, q, z_approach=0.06)

# Open the gripper to place the utensil in the container
open_gripper()

# Move back to the initial position
goto_pose(p, q, z_approach=0.06)

# Repeat for other utensils
for utensil in utensils[1:]:
    p, q = sample_grasp_pose(utensil)
    goto_pose(p, q, z_approach=0.06)
    close_gripper()
    goto_pose(container_pose, q, z_approach=0.06)
    open_gripper()
    goto_pose(p, q, z_approach=0.06)
