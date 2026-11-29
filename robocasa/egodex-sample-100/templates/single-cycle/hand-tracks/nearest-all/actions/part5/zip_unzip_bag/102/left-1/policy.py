import numpy as np


def perform(selected_object):
    # Left hand, source frames 112–121.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 112
    open_gripper()  # Estimated release at source frame 121


perform(selected_object)
