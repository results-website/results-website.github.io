import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 151–221.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 151

    # Lift to the measured pose at frame 168.
    lift = grasp + [-0.0527, 0.0598, 0.0875]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8423, 0.3884, 0.3737], degrees=40.65)
    goto_pose(lift, lift_wrist)

    # Return wrist to the measured pose at frame 221.
    return_wrist = grasp + [-0.0654, 0.0458, 0.0663]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0949, -0.7046, 0.7033], degrees=15.7)
    goto_pose(return_wrist, return_wrist_wrist)
    open_gripper()  # Estimated release at source frame 221
    withdraw = return_wrist + [-0.0877, -0.0097, -0.0216]
    goto_pose(withdraw, return_wrist_wrist)


perform(selected_object)
