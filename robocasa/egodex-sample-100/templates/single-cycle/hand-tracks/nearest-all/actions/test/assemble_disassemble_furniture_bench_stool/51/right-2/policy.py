import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 66–93.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 93.
    translate = grasp + [-0.0386, -0.0312, -0.029]
    goto_pose(translate, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
