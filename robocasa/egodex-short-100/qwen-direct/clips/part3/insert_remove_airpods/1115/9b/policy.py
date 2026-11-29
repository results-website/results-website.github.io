import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the object name
object_name = "blacktip AirPods"

# Sample a grasp pose for the object
p, q = sample_grasp_pose(object_name)

# Move the gripper to the sampled pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the object
close_gripper()

# Move the gripper to a new position above the object
new_position = p + np.array([0.0, 0.0, 0.06])
new_quaternion = q

goto_pose(new_position, new_quaternion, z_approach=0.0)

# Open the gripper to release the object
open_gripper()
