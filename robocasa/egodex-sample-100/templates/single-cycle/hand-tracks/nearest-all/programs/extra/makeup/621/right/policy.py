import numpy as np


def perform(selected_object):
    # Right hand, source frames 518–551.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 518

    # Steady to the measured pose at frame 551.
    steady = grasp + [0.0038, 0.0007, 0.0019]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 551
    withdraw = steady + [-0.0168, 0.007, 0.0105]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
