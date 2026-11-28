import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 36–51.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 36

    # Tilt to the measured pose at frame 51.
    tilt = grasp + [0.0206, 0.0076, 0.0194]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.5796, -0.7692, 0.2689], degrees=18.67)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 51
    withdraw = tilt + [0.0363, 0.1006, 0.0737]
    goto_pose(withdraw, tilt_wrist)


perform(selected_object)
