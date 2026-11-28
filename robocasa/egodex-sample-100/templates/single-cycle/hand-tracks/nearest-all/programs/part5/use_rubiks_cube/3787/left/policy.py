import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–103.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Carry to the measured pose at frame 103.
    carry = grasp + [-0.0574, -0.0442, 0.029]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3144, -0.5726, -0.7571], degrees=19.02)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 103
    withdraw = carry + [-0.0027, 0.0046, 0.0037]
    goto_pose(withdraw, carry_wrist)


perform(selected_object, held_position, held_wrist)
