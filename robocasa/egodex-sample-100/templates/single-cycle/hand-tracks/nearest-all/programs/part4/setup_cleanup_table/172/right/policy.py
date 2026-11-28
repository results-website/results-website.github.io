import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 24–65.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24

    # Lift to the measured pose at frame 45.
    lift = grasp + [0.021, -0.0085, 0.085]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8043, 0.4985, -0.3234], degrees=38.72)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 50.
    carry = grasp + [-0.0061, 0.1392, 0.0904]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.9544, 0.2924, -0.0603], degrees=48.4)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 65.
    lower = grasp + [-0.0073, 0.283, -0.0565]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.8415, 0.068, -0.536], degrees=57.77)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 65
    withdraw = lower + [-0.0014, -0.0193, 0.0166]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
