import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 12–88.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 12

    # Shift to the measured pose at frame 88.
    shift = grasp + [-0.0855, -0.0724, 0.0043]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1131, -0.0557, -0.992], degrees=36.95)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 88
    withdraw = shift + [0.0048, -0.0027, 0.0087]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
