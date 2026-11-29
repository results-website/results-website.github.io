import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
utensils = ["utensil1", "utensil2", "utensil3", "utensil4", "utensil5"]
container = "container"
table = "table"

# Sample grasp pose for the first utensil
p, q = sample_grasp_pose("utensil1")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the utensil
close_gripper()

# Get the pose of the container
container_pose, _, _ = get_object_pose(container, return_bbox_extent=True)

# Move to the container's position
goto_pose(container_pose, q, z_approach=0.06)

# Open the gripper to release the utensil into the container
open_gripper()

# Move back to the table to pick up the next utensil
goto_pose(p, q, z_approach=0.06)

# Repeat the process for each utensil
for i in range(1, len(utensils)):
    p, q = sample_grasp_pose(f"utensil{i+1}")
    goto_pose(p, q, z_approach=0.06)
    close_gripper()
    goto_pose(container_pose, q, z_approach=0.06)
    open_gripper()
    goto_pose(p, q, z_approach=0.06)
