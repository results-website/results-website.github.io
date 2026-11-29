import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
stool_base = "stool_base"
stool_seat = "stool_seat"

# Sample grasp pose for the stool seat
p_seat, q_seat = sample_grasp_pose(stool_seat)

# Move to the grasp pose for the stool seat
goto_pose(p_seat, q_seat, z_approach=0.06)

# Close the gripper to grasp the stool seat
close_gripper()

# Get the pose of the stool seat
p_seat_final, q_seat_final, _ = get_object_pose(stool_seat, return_bbox_extent=True)

# Move to a position above the stool seat to lift it
p_lift = p_seat_final + np.array([0, 0, 0.1])
q_lift = q_seat_final

goto_pose(p_lift, q_lift, z_approach=0.06)

# Open the gripper to release the stool seat
open_gripper()

# Move the stool seat away from the stool base
p_move = p_seat_final + np.array([0.2, 0, 0])
q_move = q_seat_final

goto_pose(p_move, q_move, z_approach=0.06)

# Close the gripper to secure the stool seat in the new position
close_gripper()
