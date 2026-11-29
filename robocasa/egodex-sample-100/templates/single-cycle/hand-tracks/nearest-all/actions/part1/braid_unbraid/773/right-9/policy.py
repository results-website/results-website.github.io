import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 203–217.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 217.
    translate = grasp + [-0.0562, -0.0231, -0.0001]
    goto_pose(translate, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
