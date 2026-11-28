import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 130–137.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 130

    # Shift to the measured pose at frame 137.
    shift = grasp + [-0.015, 0.0003, 0.0142]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8116, -0.2353, 0.5348], degrees=10.12)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 137
    withdraw = shift + [-0.0936, 0.0431, 0.0026]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
