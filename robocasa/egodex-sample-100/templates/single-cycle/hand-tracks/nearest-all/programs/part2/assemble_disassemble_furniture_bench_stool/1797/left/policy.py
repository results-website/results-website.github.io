import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 24–63.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24

    # Turn to the measured pose at frame 63.
    turn = grasp + [0.0056, -0.0027, -0.0055]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[0.6485, -0.7435, 0.1633], degrees=17.7)
    goto_pose(turn, turn_wrist)
    open_gripper()  # Estimated release at source frame 63
    withdraw = turn + [0.0006, 0.0001, 0.0003]
    goto_pose(withdraw, turn_wrist)


perform(selected_object)
