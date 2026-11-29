import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
cream = "cream"
box = "box"
tablecloth = "tablecloth"

# Sample grasp pose for the cream
p_cream, q_cream = sample_grasp_pose(cream)

# Move to the cream's grasp pose
goto_pose(p_cream, q_cream, z_approach=0.06)

# Close the gripper to grasp the cream
close_gripper()

# Get the pose of the box
p_box, q_box, _ = get_object_pose(box, return_bbox_extent=True)

# Move to the box's position
goto_pose(p_box, q_box, z_approach=0.06)

# Open the gripper to place the cream on the box
open_gripper()

# Move slightly above the box to ensure the cream is placed correctly
p_box_above = p_box + np.array([0, 0, 0.06])
q_box_above = q_box
goto_pose(p_box_above, q_box_above, z_approach=0.0)

# Close the gripper to secure the cream on the box
close_gripper()
