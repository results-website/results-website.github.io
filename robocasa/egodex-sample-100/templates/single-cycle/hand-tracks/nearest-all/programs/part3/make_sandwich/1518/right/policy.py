import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 514–536.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 514

    # Shift to the measured pose at frame 536.
    shift = grasp + [0.0246, -0.0059, -0.0037]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7823, 0.1393, -0.6071], degrees=11.41)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 536
    withdraw = shift + [0.0807, 0.0202, -0.0068]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
