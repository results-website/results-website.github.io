import numpy as np


def perform(selected_object):
    # Right hand, source frames 15–24.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 15

    # Steady to the measured pose at frame 24.
    steady = grasp + [0.0081, 0.0037, -0.0108]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 24
    withdraw = steady + [0.0626, -0.0516, 0.0345]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
