import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
white_box = "white_box"
white_piece = "white_piece"

# Sample grasp pose for the white piece
p_piece, q_piece = sample_grasp_pose(white_piece)

# Move to the grasp pose of the white piece
goto_pose(p_piece, q_piece, z_approach=0.06)

# Close the gripper to grasp the white piece
close_gripper()

# Get the pose of the white piece
piece_pose = get_object_pose(white_piece, return_bbox_extent=False)
piece_center, piece_quat, _ = piece_pose

# Move to the position above the white box
box_pose = get_object_pose(white_box, return_bbox_extent=False)
box_center, _, _ = box_pose
box_target = box_center + np.array([0, 0, 0.06])

# Move to the target position above the white box
goto_pose(box_target, piece_quat, z_approach=0.06)

# Open the gripper to place the white piece on the white box
open_gripper()

# Move to the final position to place the white piece on the white box
final_target = box_center + np.array([0, 0, -0.02])
goto_pose(final_target, piece_quat, z_approach=0.0)

# Close the gripper to secure the white piece on the white box
close_gripper()
