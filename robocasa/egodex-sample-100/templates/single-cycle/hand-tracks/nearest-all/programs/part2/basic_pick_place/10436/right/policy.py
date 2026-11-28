import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–84.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 56.
    lift = grasp + [0.0337, -0.007, 0.0946]
    goto_pose(lift, grasp_wrist)

    # Carry to the measured pose at frame 84.
    carry = grasp + [0.1893, 0.2156, 0.0172]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9715, 0.0678, 0.2271], degrees=53.23)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 84
    withdraw = carry + [0.0179, 0.0106, -0.0008]
    goto_pose(withdraw, carry_wrist)


perform(selected_object, held_position, held_wrist)
