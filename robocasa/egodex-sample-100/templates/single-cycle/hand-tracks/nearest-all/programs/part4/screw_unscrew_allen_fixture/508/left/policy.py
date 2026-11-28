import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 13–105.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 105.
    steady = grasp + [-0.0006, -0.0006, -0.0008]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
