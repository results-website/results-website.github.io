import numpy as np


def perform(selected_object):
    # Left hand, source frames 222–227.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 222

    # Steady to the measured pose at frame 227.
    steady = grasp + [-0.0003, -0.0016, 0.001]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 227
    withdraw = steady + [0.0067, 0.0011, -0.0042]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
