import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 24–33.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24

    # Lower to the measured pose at frame 33.
    lower = grasp + [0.0164, -0.006, -0.0208]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7026, 0.6379, 0.3155], degrees=8.81)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 33
    withdraw = lower + [0.0133, 0.2581, 0.1256]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
