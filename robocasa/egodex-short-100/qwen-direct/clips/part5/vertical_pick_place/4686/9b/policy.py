import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
purell_bottle = "purell_bottle"
table = "table"
container = "container"

# Sample grasp pose for the purell bottle
p_bottle, q_bottle = sample_grasp_pose(purell_bottle)

# Move to the grasp pose of the purell bottle
goto_pose(p_bottle, q_bottle, z_approach=0.06)

# Close the gripper to grasp the purell bottle
close_gripper()

# Get the pose of the container
p_container, q_container, _ = get_object_pose(container, return_bbox_extent=True)

# Move to the container's position
goto_pose(p_container, q_container, z_approach=0.06)

# Open the gripper to place the purell bottle
open_gripper()

# Move to a new position on the table to place the purell bottle vertically
p_new_position = p_container + np.array([0.1, 0, 0])  # Adjust as needed
q_new_orientation = R.from_euler('xyz', [0, 0, 0]).as_quat()  # Adjust orientation as needed

# Move to the new position
goto_pose(p_new_position, q_new_orientation, z_approach=0.06)

# Close the gripper to place the purell bottle
close_gripper()
