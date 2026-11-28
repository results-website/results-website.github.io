import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 159–217.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 159

    # Tilt to the measured pose at frame 163.
    tilt = grasp + [0.0174, 0.0029, 0.0273]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8781, 0.4163, 0.2358], degrees=20.44)
    goto_pose(tilt, tilt_wrist)

    # Tilt to the measured pose at frame 176.
    tilt = grasp + [0.0015, 0.0017, 0.0305]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6821, 0.7312, -0.0068], degrees=51.72)
    goto_pose(tilt, tilt_wrist)

    # Lower to the measured pose at frame 217.
    lower = grasp + [-0.0046, -0.0005, -0.0184]
    goto_pose(lower, grasp_wrist)
    open_gripper()  # Estimated release at source frame 217
    withdraw = lower + [-0.0845, 0.0774, -0.0081]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
