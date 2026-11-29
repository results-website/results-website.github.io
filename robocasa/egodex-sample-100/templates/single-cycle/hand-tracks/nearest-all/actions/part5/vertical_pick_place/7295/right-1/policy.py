import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 58–67.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 67.
    translate = grasp + [-0.0148, 0.0248, 0.0272]
    goto_pose(translate, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
