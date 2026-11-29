import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
black_wheel = "black wheel"
yellow_plate = "yellow plate"

# Sample grasp pose for the black wheel
p_wheel, q_wheel = sample_grasp_pose(black_wheel)

# Move to the grasp pose of the black wheel
goto_pose(p_wheel, q_wheel, z_approach=0.06)

# Close the gripper to grasp the black wheel
close_gripper()

# Get the pose of the yellow plate
p_plate, q_plate, _ = get_object_pose(yellow_plate, return_bbox_extent=True)

# Calculate the target position above the yellow plate
target_position = p_plate + np.array([0, 0, 0.06])

# Move to the target position above the yellow plate
goto_pose(target_position, q_plate, z_approach=0.0)

# Open the gripper to release the black wheel
open_gripper()
