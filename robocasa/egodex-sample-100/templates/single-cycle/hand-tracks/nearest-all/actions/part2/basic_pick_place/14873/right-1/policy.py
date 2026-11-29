import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 36–55.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 43.
    translate = grasp + [0.0146, -0.0276, 0.0094]
    goto_pose(translate, grasp_wrist)
    open_gripper()  # Estimated release at source frame 55


perform(selected_object, held_position, held_wrist)
