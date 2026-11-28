import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 85–91.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 91.
    steady = grasp + [0.0035, 0.0038, -0.0015]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
