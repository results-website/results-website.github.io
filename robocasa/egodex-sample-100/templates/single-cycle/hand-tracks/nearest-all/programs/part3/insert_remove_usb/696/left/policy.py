import numpy as np


def perform(selected_object):
    # Left hand, source frames 34–105.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 34

    # Steady to the measured pose at frame 105.
    steady = grasp + [0.0097, 0.0024, -0.003]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 105
    withdraw = steady + [0.0003, 0.0003, -0.0001]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
