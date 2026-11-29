import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 75–88.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 88.
    translate = grasp + [-0.029, 0.0105, 0.006]
    goto_pose(translate, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
