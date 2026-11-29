import numpy as np


def perform(selected_object):
    # Right hand, source frames 178–178.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 178
    # This fragment ends during the inferred hold.


perform(selected_object)
