import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 18–76.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 18

    # Carry to the measured pose at frame 76.
    carry = grasp + [0.0731, -0.1262, 0.0297]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.2098, 0.4276, -0.8793], degrees=22.45)
    goto_pose(carry, carry_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
