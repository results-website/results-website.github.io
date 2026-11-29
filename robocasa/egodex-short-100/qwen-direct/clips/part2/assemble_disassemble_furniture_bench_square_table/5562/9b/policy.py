import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
table_base = "table_base"
table_leg = "table_leg"

# Sample grasp pose for the table leg
p_leg, q_leg = sample_grasp_pose(table_leg)

# Move to the grasp pose
goto_pose(p_leg, q_leg, z_approach=0.06)

# Close the gripper to grasp the table leg
close_gripper()

# Get the current pose of the table leg
leg_pose = get_object_pose(table_leg)

# Move the table leg to its target position
target_position = leg_pose[0] + np.array([0.0, 0.0, 0.06])
target_quaternion = leg_pose[1]

goto_pose(target_position, target_quaternion, z_approach=0.0)

# Open the gripper to release the table leg
open_gripper()
