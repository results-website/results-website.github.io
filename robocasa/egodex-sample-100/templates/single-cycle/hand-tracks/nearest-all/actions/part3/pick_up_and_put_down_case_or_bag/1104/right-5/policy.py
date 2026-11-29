import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 243–253.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 253.
    lower = grasp + [0.028, 0.0208, -0.0205]
    goto_pose(lower, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
