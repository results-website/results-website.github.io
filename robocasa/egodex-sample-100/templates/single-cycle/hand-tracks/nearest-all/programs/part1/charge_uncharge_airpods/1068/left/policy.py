import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 12–62.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 12

    # Carry to the measured pose at frame 37.
    carry = grasp + [-0.0615, -0.0492, 0.0149]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6203, -0.0357, -0.7835], degrees=31.92)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 62.
    carry = grasp + [-0.0287, 0.0101, 0.0137]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9723, -0.1828, 0.1455], degrees=31.35)
    goto_pose(carry, carry_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
