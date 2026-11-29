import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 208–248.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 223.
    steady = grasp + [-0.0189, 0.0048, 0.0004]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 248


perform(selected_object, held_position, held_wrist)
