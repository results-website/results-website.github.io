import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 21–126.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 21

    # Carry to the measured pose at frame 126.
    carry = grasp + [0.0277, 0.1144, 0.0442]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.4707, -0.6786, 0.5639], degrees=34.88)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 126
    withdraw = carry + [-0.099, -0.0037, 0.051]
    goto_pose(withdraw, carry_wrist)


perform(selected_object)
