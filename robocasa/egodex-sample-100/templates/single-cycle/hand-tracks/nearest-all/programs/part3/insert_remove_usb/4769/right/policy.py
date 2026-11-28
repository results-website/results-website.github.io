import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 30–116.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 30

    # Lift to the measured pose at frame 116.
    lift = grasp + [0.0762, -0.0148, 0.0578]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8546, 0.3848, -0.3487], degrees=50.13)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 116
    withdraw = lift + [-0.1163, -0.059, 0.0408]
    goto_pose(withdraw, lift_wrist)


perform(selected_object)
