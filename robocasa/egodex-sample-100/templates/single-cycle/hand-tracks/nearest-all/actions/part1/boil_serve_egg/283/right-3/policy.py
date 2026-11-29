import numpy as np


def perform(selected_object):
    # Right hand, source frames 66–82.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 66

    # Translate to the measured pose at frame 82.
    translate = grasp + [-0.0697, -0.1059, -0.0164]
    goto_pose(translate, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
