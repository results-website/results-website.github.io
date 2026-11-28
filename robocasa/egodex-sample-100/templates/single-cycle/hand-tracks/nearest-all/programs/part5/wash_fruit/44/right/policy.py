import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 25–71.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 25

    # Shift to the measured pose at frame 71.
    shift = grasp + [-0.0025, 0.0097, 0.0183]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6448, -0.7527, -0.1328], degrees=10.47)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 71
    withdraw = shift + [-0.0019, 0.0023, 0.0326]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
