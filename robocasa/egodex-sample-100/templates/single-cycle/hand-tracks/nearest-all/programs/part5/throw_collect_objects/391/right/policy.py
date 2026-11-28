import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 99–105.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 99

    # Shift to the measured pose at frame 105.
    shift = grasp + [-0.0452, 0.1789, -0.0164]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.062, -0.4773, 0.8765], degrees=34.82)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 105
    withdraw = shift + [0.0236, -0.1492, -0.1009]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
