import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
box = "box"
tape = "tape"

# Sample grasp pose for the tape
p_tape, q_tape = sample_grasp_pose(tape)

# Move to the tape's grasp pose
goto_pose(p_tape, q_tape, z_approach=0.06)

# Close the gripper to grasp the tape
close_gripper()

# Get the pose of the box
p_box, q_box, _ = get_object_pose(box, return_bbox_extent=True)

# Calculate the target position above the box
target_position = p_box + np.array([0, 0, 0.06])

# Move to the target position above the box
goto_pose(target_position, q_box, z_approach=0.0)

# Open the gripper to place the tape on the box
open_gripper()

# Move to the box's grasp pose
p_box_grasp, q_box_grasp = sample_grasp_pose(box)
goto_pose(p_box_grasp, q_box_grasp, z_approach=0.06)

# Close the gripper to grasp the box
close_gripper()

# Move to the target position above the tape
target_position_tape = p_tape + np.array([0, 0, 0.06])
goto_pose(target_position_tape, q_tape, z_approach=0.0)

# Open the gripper to place the box on the tape
open_gripper()
