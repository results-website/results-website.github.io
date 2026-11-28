import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 705–738.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 725.
    lift = grasp + [-0.076, 0.0623, 0.0721]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7334, -0.6746, -0.0839], degrees=37.41)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 730.
    carry = grasp + [-0.0598, 0.1299, 0.0694]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9599, -0.2153, 0.1796], degrees=41.48)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 738.
    carry = grasp + [-0.032, 0.124, 0.0525]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9816, 0.104, 0.1601], degrees=38.48)
    goto_pose(carry, carry_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
