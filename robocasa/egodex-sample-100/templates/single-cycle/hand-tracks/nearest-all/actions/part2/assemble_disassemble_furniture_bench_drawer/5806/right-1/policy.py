import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 18–33.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 21.
    steady = grasp + [0.0032, -0.0049, -0.0173]
    goto_pose(steady, grasp_wrist)

    # Translate to the measured pose at frame 33.
    translate = grasp + [-0.0056, -0.1072, 0.0183]
    goto_pose(translate, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
