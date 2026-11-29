import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–9.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 9.
    steady = grasp + [0.0002, 0.0004, -0.0001]
    goto_pose(steady, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
