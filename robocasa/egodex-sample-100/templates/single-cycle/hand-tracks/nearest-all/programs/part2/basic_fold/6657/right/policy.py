import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 58–116.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 58

    # Shift to the measured pose at frame 85.
    shift = grasp + [-0.1057, 0.1159, 0.0009]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5034, -0.5968, 0.6249], degrees=48.06)
    goto_pose(shift, shift_wrist)

    # Shift to the measured pose at frame 116.
    shift = grasp + [-0.0444, 0.0438, 0.0541]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1305, -0.8816, 0.4536], degrees=12.1)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
