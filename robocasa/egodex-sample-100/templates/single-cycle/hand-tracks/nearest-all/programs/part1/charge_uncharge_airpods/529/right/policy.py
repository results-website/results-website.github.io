import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 6–88.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 6

    # Carry to the measured pose at frame 88.
    carry = grasp + [0.0454, 0.0131, 0.0079]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.5476, 0.5734, -0.6094], degrees=33.64)
    goto_pose(carry, carry_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
