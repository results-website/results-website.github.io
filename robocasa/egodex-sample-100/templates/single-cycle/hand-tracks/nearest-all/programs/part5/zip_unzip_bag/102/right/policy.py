import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 45–66.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 45

    # Shift to the measured pose at frame 55.
    shift = grasp + [0.132, -0.0747, -0.0407]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4876, -0.0933, -0.8681], degrees=33.43)
    goto_pose(shift, shift_wrist)

    # Shift to the measured pose at frame 66.
    shift = grasp + [-0.0358, -0.02, 0.0064]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9955, 0.0792, 0.052], degrees=22.86)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 66
    withdraw = shift + [-0.0755, 0.0435, -0.0357]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
