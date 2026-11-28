import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 192–227.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 192

    # Tilt to the measured pose at frame 227.
    tilt = grasp + [0.0147, 0.0221, 0.0054]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8873, -0.4059, -0.2189], degrees=39.74)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 227
    withdraw = tilt + [-0.0171, 0.0119, -0.0055]
    goto_pose(withdraw, tilt_wrist)


perform(selected_object)
