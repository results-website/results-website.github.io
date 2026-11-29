import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–6.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 6.
    steady = grasp + [0.0084, 0.0115, 0.0118]
    goto_pose(steady, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
