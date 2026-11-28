import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 20–132.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 20

    # Steady to the measured pose at frame 132.
    steady = grasp + [-0.0109, -0.0033, 0.0065]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5796, -0.2301, -0.7818], degrees=10.73)
    goto_pose(steady, steady_wrist)
    open_gripper()  # Estimated release at source frame 132
    withdraw = steady + [-0.012, -0.0215, -0.0332]
    goto_pose(withdraw, steady_wrist)


perform(selected_object)
