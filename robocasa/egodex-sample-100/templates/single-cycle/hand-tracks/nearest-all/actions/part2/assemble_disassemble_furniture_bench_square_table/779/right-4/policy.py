import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–15.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 15.
    steady = grasp + [0.0001, -0.0003, 0.0]
    goto_pose(steady, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
