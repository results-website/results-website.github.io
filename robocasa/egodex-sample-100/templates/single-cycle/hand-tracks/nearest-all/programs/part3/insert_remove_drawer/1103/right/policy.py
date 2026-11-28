import numpy as np


def perform(selected_object):
    # Right hand, source frames 18–73.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 18

    # Carry to the measured pose at frame 73.
    carry = grasp + [-0.0544, 0.0061, 0.0245]
    goto_pose(carry, grasp_wrist)
    open_gripper()  # Estimated release at source frame 73
    withdraw = carry + [-0.0813, 0.0354, -0.0277]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
