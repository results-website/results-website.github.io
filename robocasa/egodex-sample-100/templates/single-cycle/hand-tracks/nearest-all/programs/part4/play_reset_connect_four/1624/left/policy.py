import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 24–98.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24

    # Shift to the measured pose at frame 98.
    shift = grasp + [0.0182, -0.0151, -0.0085]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6594, -0.7502, -0.0485], degrees=13.21)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 98
    withdraw = shift + [-0.0332, 0.0424, 0.0689]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
