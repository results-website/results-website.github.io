import numpy as np


def perform(selected_object):
    # Right hand, source frames 55–67.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 55

    # Shift to the measured pose at frame 67.
    shift = grasp + [-0.0096, 0.0215, 0.0159]
    goto_pose(shift, grasp_wrist)
    open_gripper()  # Estimated release at source frame 67
    withdraw = shift + [-0.0871, 0.0558, -0.0741]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
