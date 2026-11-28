import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 19–40.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 19

    # Shift to the measured pose at frame 40.
    shift = grasp + [-0.0811, -0.0526, -0.0076]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.336, -0.7279, 0.5977], degrees=27.59)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 40
    withdraw = shift + [0.0777, -0.1057, 0.028]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
