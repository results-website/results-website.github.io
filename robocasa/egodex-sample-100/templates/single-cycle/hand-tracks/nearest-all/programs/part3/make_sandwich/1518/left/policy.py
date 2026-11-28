import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 471–536.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 471

    # Carry to the measured pose at frame 496.
    carry = grasp + [0.0901, 0.0545, -0.0398]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.1568, -0.2819, 0.9465], degrees=32.39)
    goto_pose(carry, carry_wrist)

    # Lift to the measured pose at frame 504.
    lift = grasp + [0.0296, 0.0452, 0.1031]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7318, -0.6054, 0.3129], degrees=52.66)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 510.
    carry = grasp + [-0.036, -0.0113, 0.1187]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9335, -0.3029, -0.1918], degrees=33.05)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 536.
    lower = grasp + [-0.0255, 0.0068, 0.0098]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.9766, 0.1146, -0.1819], degrees=20.78)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 536
    withdraw = lower + [0.0698, 0.0619, -0.0545]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
