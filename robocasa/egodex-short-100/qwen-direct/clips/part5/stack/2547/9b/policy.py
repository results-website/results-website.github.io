import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
duck1 = "duck"
duck2 = "duck"

# Step 1: Move to the first duck and grasp it
p1, q1 = sample_grasp_pose(duck1)
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Step 2: Move the first duck to the second duck
p2, q2 = sample_grasp_pose(duck2)
goto_pose(p2, q2, z_approach=0.06)
open_gripper()

# Step 3: Place the first duck on top of the second duck
p3, q3 = sample_grasp_pose(duck2)
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Step 4: Move away from the stacked ducks
p4, q4 = sample_grasp_pose(duck2)
goto_pose(p4, q4, z_approach=0.06)
open_gripper()
