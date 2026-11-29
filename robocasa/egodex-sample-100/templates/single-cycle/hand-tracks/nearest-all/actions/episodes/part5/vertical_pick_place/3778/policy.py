import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_lid_1_1(selected_object):
    # Right hand, source frames 12–12.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 12
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def carry_lid_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 12–37.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 28.
    lift = grasp + [0.0478, -0.0603, 0.1451]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.0922, -0.531, -0.8423], degrees=13.88)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 34.
    carry = grasp + [0.1144, -0.1462, 0.1402]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3069, -0.0889, -0.9476], degrees=33.98)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 37.
    lower = grasp + [0.1186, -0.1599, 0.1191]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4488, 0.0267, -0.8932], degrees=38.9)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 37
    withdraw = lower + [0.0046, -0.002, -0.0016]
    goto_pose(withdraw, lower_wrist)
    return lower, lower_wrist


def perform():
    object_lid_1 = 'nearest'

    # Phase 1 · picks up the lid
    held_position, held_wrist = carry_lid_1_1(object_lid_1)
    raise RuntimeError('Phase 1: The approach supports a gripper closure. The proposed carry has no measured displacement here.')

    # Phase 2 · places the lid inside the container
    held_position, held_wrist = carry_lid_2_1(object_lid_1, held_position, held_wrist)


perform()
