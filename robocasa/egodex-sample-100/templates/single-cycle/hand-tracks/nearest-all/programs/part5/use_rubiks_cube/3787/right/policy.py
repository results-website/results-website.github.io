import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 9–78.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 9

    # Steady to the measured pose at frame 78.
    steady = grasp + [0.0057, 0.0043, 0.0079]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3408, -0.9378, 0.0667], degrees=8.39)
    goto_pose(steady, steady_wrist)
    open_gripper()  # Estimated release at source frame 78
    withdraw = steady + [-0.0059, -0.0058, 0.0291]
    goto_pose(withdraw, steady_wrist)


perform(selected_object)
