import numpy as np


def perform(selected_object):
    # Right hand, source frames 25–37.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 25

    # Lift to the measured pose at frame 28.
    lift = grasp + [0.0127, 0.0022, 0.0347]
    goto_pose(lift, grasp_wrist)
    open_gripper()  # Estimated release at source frame 37


perform(selected_object)
