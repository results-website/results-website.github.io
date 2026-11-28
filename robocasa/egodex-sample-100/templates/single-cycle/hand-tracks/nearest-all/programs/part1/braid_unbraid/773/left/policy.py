import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 176–224.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 176

    # Shift to the measured pose at frame 224.
    shift = grasp + [-0.0745, 0.0569, -0.022]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.4949, -0.8274, -0.2653], degrees=17.11)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 224
    withdraw = shift + [-0.0781, 0.0206, 0.008]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
