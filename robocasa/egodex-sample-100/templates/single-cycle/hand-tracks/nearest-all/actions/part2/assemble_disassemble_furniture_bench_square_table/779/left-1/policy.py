import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 6–9.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 9.
    steady = grasp + [0.0026, 0.0045, 0.0068]
    goto_pose(steady, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
