import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_t_shirt_1_1(selected_object):
    # Left hand, source frames 132–143.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 132

    # Shift to the measured pose at frame 143.
    shift = grasp + [0.0271, 0.049, 0.0154]
    goto_pose(shift, grasp_wrist)
    open_gripper()  # Estimated release at source frame 143
    withdraw = shift + [-0.1628, -0.1349, 0.0524]
    goto_pose(withdraw, grasp_wrist)
    return shift, grasp_wrist


def other_t_shirt_2_1(selected_object):
    # Right hand, source frames 160–172.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 160

    # Shift to the measured pose at frame 172.
    shift = grasp + [0.0323, -0.0282, -0.0093]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8836, -0.07, -0.4629], degrees=21.13)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 172
    withdraw = shift + [0.0422, 0.07, 0.0613]
    goto_pose(withdraw, shift_wrist)
    return shift, shift_wrist


def other_t_shirt_3_1(selected_object):
    # Right hand, source frames 223–229.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 223

    # Shift to the measured pose at frame 229.
    shift = grasp + [-0.0189, -0.1302, -0.0358]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.4793, 0.4673, -0.7429], degrees=23.37)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def perform():
    object_t_shirt_1 = 'nearest'

    # Phase 3 · lays the t-shirt flat on the bed
    held_position, held_wrist = other_t_shirt_1_1(object_t_shirt_1)

    # Phase 4 · folds the right sleeve of the t-shirt inward
    held_position, held_wrist = other_t_shirt_2_1(object_t_shirt_1)

    # Phase 5 · folds the left sleeve of the t-shirt inward
    held_position, held_wrist = other_t_shirt_3_1(object_t_shirt_1)


perform()
