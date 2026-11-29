import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
duck = "yellow duck"
dustpan = "white dustpan"

# Sample grasp pose for the duck
p_duck, q_duck = sample_grasp_pose(duck)

# Move to the duck's position
goto_pose(p_duck, q_duck, z_approach=0.06)

# Close the gripper to pick up the duck
close_gripper()

# Get the pose of the dustpan
p_dustpan, q_dustpan, _ = get_object_pose(dustpan, return_bbox_extent=True)

# Move to the dustpan's position
goto_pose(p_dustpan, q_dustpan, z_approach=0.06)

# Open the gripper to place the duck in the dustpan
open_gripper()

# Move back to the original position
goto_pose(p_duck, q_duck, z_approach=0.06)

# Close the gripper to release the duck
close_gripper()
