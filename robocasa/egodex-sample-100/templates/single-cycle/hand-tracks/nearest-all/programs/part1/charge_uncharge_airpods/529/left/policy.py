import numpy as np


def perform(selected_object):
    # Left hand, source frames 30–88.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 30

    # Shift to the measured pose at frame 88.
    shift = grasp + [-0.0047, -0.0097, -0.018]
    goto_pose(shift, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
