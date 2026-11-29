import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_shirt_1_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 378–401.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 391.
    tilt = grasp + [-0.0484, 0.3571, -0.1694]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7916, 0.4029, 0.4593], degrees=100.2)
    goto_pose(tilt, tilt_wrist)

    # Shift to the measured pose at frame 401.
    shift = grasp + [0.0084, 0.3226, -0.1502]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7117, 0.4133, 0.568], degrees=73.6)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_shirt_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 401–416.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 406.
    lift = grasp + [-0.0005, -0.0998, 0.0874]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9901, 0.1183, -0.075], degrees=66.27)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 411.
    carry = grasp + [-0.0241, -0.193, 0.084]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.988, 0.1044, -0.1139], degrees=81.72)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 416.
    lower = grasp + [-0.0369, -0.2317, 0.0029]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.9179, 0.1889, -0.3491], degrees=79.9)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 416
    withdraw = lower + [-0.0232, 0.0753, 0.1699]
    goto_pose(withdraw, lower_wrist)
    return lower, lower_wrist


def other_shirt_2_2(selected_object):
    # Right hand, source frames 432–440.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 432

    # Shift to the measured pose at frame 440.
    shift = grasp + [0.0274, 0.0292, 0.0051]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.3076, 0.11, -0.9451], degrees=8.91)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 440
    withdraw = shift + [-0.0551, -0.0758, 0.0947]
    goto_pose(withdraw, shift_wrist)
    return shift, shift_wrist


def perform(held_position, held_wrist):
    object_shirt_1 = 'nearest'

    # Phase 5 · folds shirt widthwise
    held_position, held_wrist = other_shirt_1_1(object_shirt_1, held_position, held_wrist)

    # Phase 6 · tucks in ends of folded shirt
    held_position, held_wrist = other_shirt_2_1(object_shirt_1, held_position, held_wrist)
    held_position, held_wrist = other_shirt_2_2(object_shirt_1)


perform(held_position, held_wrist)
