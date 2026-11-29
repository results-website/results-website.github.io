import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the bookshelf and table landmarks
bookshelf = "bookshelf"
table = "table"

# Sample grasp pose for the first book
p1, q1 = sample_grasp_pose("book1")
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Move the first book to the table
goto_pose(np.array([0.0, 0.0, 0.0]), q1, z_approach=0.06)
open_gripper()

# Sample grasp pose for the second book
p2, q2 = sample_grasp_pose("book2")
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Move the second book to the table
goto_pose(np.array([0.0, 0.0, 0.0]), q2, z_approach=0.06)
open_gripper()

# Sample grasp pose for the third book
p3, q3 = sample_grasp_pose("book3")
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Move the third book to the table
goto_pose(np.array([0.0, 0.0, 0.0]), q3, z_approach=0.06)
open_gripper()
