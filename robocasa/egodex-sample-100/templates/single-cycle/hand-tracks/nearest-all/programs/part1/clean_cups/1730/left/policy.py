import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 5–172.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 5

    # Tilt to the measured pose at frame 172.
    tilt = grasp + [0.0071, -0.0232, -0.0016]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4476, 0.8095, -0.3799], degrees=58.04)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 172
    withdraw = tilt + [0.0002, 0.0016, 0.0007]
    goto_pose(withdraw, tilt_wrist)


perform(selected_object)
