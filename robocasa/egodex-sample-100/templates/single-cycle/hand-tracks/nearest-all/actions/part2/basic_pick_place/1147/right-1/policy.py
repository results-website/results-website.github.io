import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 15–18.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 18.
    lift = grasp + [0.0017, 0.0074, 0.0283]
    goto_pose(lift, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
