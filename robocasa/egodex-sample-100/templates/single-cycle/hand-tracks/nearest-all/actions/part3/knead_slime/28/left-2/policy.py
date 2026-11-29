import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 147–162.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 162.
    steady = grasp + [0.0069, 0.016, 0.0082]
    goto_pose(steady, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
