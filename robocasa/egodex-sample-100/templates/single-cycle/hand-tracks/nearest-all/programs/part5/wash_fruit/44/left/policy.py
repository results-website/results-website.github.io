import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 61–101.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 61

    # Tilt to the measured pose at frame 101.
    tilt = grasp + [0.0124, 0.0208, -0.0217]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.663, 0.648, 0.375], degrees=24.0)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 101
    withdraw = tilt + [-0.0019, 0.0134, 0.0212]
    goto_pose(withdraw, tilt_wrist)


perform(selected_object)
