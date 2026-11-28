import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 394–408.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 394

    # Lower to the measured pose at frame 408.
    lower = grasp + [-0.0414, 0.0004, -0.0561]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9374, -0.2581, -0.2338], degrees=29.29)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 408
    withdraw = lower + [-0.0361, -0.0271, -0.0113]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
