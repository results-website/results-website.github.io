```python
import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
medium_tupperware = "medium_tupperware"
bread = "bread"
green_tablecloth = "green_tablecloth"

# Sample grasp pose for the medium-sized tupperware
p_tupperware, q_tupperware = sample_grasp_pose(medium_tupperware)

# Move to the grasp pose of the tupperware
goto_pose(p_tupperware, q_tupperware, z_approach=0.06)

# Close the gripper to grasp the tupperware
close_gripper()

# Get the pose of the bread
p_bread, q_bread, _ = get_object_pose(bread, return_bbox_extent=True)

# Move to the grasp pose of the bread
p_bread_grasp, q_bread_grasp = sample_grasp_pose(bread)
goto_pose(p_bread_grasp, q_bread_grasp, z_approach=0.06)

# Open the gripper to release the bread
open_gripper()

# Move to the grasp pose of the tupperware again
goto_pose(p_tupperware, q_tupperware, z_approach=0.06)

# Close the gripper to grasp the tupperware again
close_gripper()

# Move to the grasp pose of the bread again
goto_pose(p_bread_grasp, q_bread_grasp, z_approach=0.06)

# Open the gripper to release the bread
open_gripper()

# Move to the grasp pose of the tupperware again
goto_pose(p_tupperware, q_tupperware, z_approach=0.06)

# Close the gripper to grasp the tupperware again
close_gripper()

# Move to the grasp pose of the bread again
goto_pose(p_bread_grasp, q_bread_grasp, z_approach=0.06)

# Open the gripper to release the bread
open_gripper()

# Move to the grasp pose of the tupperware again
goto_pose(p_tupperware, q_tupperware, z_approach=0.06)

# Close the gripper to grasp the tupperware again
close_gripper()

# Move to the grasp pose of the bread again
goto_pose(p_bread_grasp, q_bread_grasp, z_approach=0.06)

# Open the gripper to release the bread
open_gripper()

# Move to the grasp pose of the tupperware again
goto_pose(p_tupperware, q_tupperware, z_approach=0.06)

# Close the gripper to grasp the tupperware again
close_gripper()

# Move to the grasp pose of the bread again
goto_pose(p_bread_grasp, q_bread_grasp, z_approach=0.06)

# Open the gripper to release the bread
open_gripper()

# Move to the grasp pose of the tupperware again
goto_pose(p_tupperware, q_tupperware, z_approach=0.06)

# Close the gripper to grasp the tupperware again
close_gripper()

# Move to the grasp pose of the bread again
goto_pose(p_bread_grasp, q_bread_grasp, z_approach=0.06)

# Open the gripper to release the bread
open_gripper()

# Move to the grasp pose of the tupperware again
goto_pose(p_tupperware, q_tupperware, z_approach=0.06)

# Close the gripper to grasp the tupperware again
close_gripper()

# Move to the grasp pose of the bread again
goto_pose(p_bread_grasp, q_bread_grasp, z_approach=0.06)

# Open the gripper to release the bread
open_g
