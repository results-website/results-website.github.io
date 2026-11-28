import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 407–444.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 407

    # Shift to the measured pose at frame 444.
    shift = grasp + [-0.0092, 0.1077, 0.007]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3335, -0.765, 0.5509], degrees=18.35)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 444
    withdraw = shift + [0.0045, -0.0943, 0.0013]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
