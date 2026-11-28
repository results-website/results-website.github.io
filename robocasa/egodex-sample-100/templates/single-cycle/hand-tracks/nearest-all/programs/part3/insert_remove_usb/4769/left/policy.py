import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 64–119.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 64

    # Lift to the measured pose at frame 119.
    lift = grasp + [-0.0201, 0.0269, 0.0445]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8469, 0.5285, 0.0588], degrees=14.29)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 119
    withdraw = lift + [-0.0977, 0.0335, 0.0123]
    goto_pose(withdraw, lift_wrist)


perform(selected_object)
