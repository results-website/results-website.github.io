import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the object and landmark names
bread = "bread"
table = "table"

# Sample grasp pose for the bread
p_bread, q_bread = sample_grasp_pose(bread)

# Move to the grasp pose
goto_pose(p_bread, q_bread, z_approach=0.06)

# Close the gripper to grasp the bread
close_gripper()

# Get the pose of the bread
p_bread_final, q_bread_final, _ = get_object_pose(bread, return_bbox_extent=True)

# Move to a new position above the bread
p_new = p_bread_final + np.array([0, 0, 0.06])
q_new = q_bread_final

goto_pose(p_new, q_new, z_approach=0.06)

# Open the gripper to release the bread
open_gripper()

# Move the bread to a vertical orientation
# Assuming the bread is placed vertically by rotating it 90 degrees around the x-axis
r = R.from_euler('x', 90, degrees=True)
q_vertical = r.as_quat()

# Move to the final position with the bread in a vertical orientation
p_final = p_bread_final
goto_pose(p_final, q_vertical, z_approach=0.06)
