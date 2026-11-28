import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–19.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 19.
    steady = grasp + [0.0001, 0.0004, 0.0001]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 19
    withdraw = steady + [-0.0002, 0.0001, 0.0002]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object, held_position, held_wrist)
