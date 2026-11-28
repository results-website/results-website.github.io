import numpy as np


def perform(selected_object):
    # Right hand, source frames 15–131.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 15

    # Lower to the measured pose at frame 131.
    lower = grasp + [0.0142, 0.0168, -0.0222]
    goto_pose(lower, grasp_wrist)
    open_gripper()  # Estimated release at source frame 131
    withdraw = lower + [-0.0044, -0.0131, 0.0274]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
