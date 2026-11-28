import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 9–103.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 9

    # Lift to the measured pose at frame 15.
    lift = grasp + [-0.0056, 0.0027, 0.0756]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9871, -0.129, -0.0946], degrees=38.68)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 25.
    carry = grasp + [-0.049, -0.0477, 0.0729]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.871, -0.1674, -0.4618], degrees=49.05)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 103.
    lower = grasp + [-0.0432, -0.0558, 0.0461]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.89, -0.0654, -0.4513], degrees=35.94)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
