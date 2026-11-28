import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 15–42.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 15

    # Tilt to the measured pose at frame 33.
    tilt = grasp + [0.0216, 0.0094, -0.0228]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.4296, -0.9014, -0.0544], degrees=63.59)
    goto_pose(tilt, tilt_wrist)

    # Return wrist to the measured pose at frame 42.
    return_wrist = grasp + [0.0172, 0.0078, 0.0115]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[0.42, -0.9028, 0.093], degrees=38.71)
    goto_pose(return_wrist, return_wrist_wrist)
    open_gripper()  # Estimated release at source frame 42
    withdraw = return_wrist + [0.0853, 0.0317, 0.0648]
    goto_pose(withdraw, return_wrist_wrist)


perform(selected_object)
