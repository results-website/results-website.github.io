import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the object and landmark names
duck = "duck"
table = "table"

# Sample grasp pose for the duck
p, q = sample_grasp_pose(duck)

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to pick up the duck
close_gripper()

# Get the current pose of the duck
duck_pose = get_object_pose(duck, return_bbox_extent=False)
duck_center, duck_quat, _ = duck_pose

# Define the new location for the duck (example: 0.5 meters to the right and 0.1 meters up)
new_position = duck_center + np.array([0.5, 0.0, 0.1])

# Move to the new position
goto_pose(new_position, duck_quat, z_approach=0.06)

# Open the gripper to release the duck
open_gripper()
