import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_lego_block_1_1(selected_object):
    # Left hand, source frames 57–60.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 57

    # Shift to the measured pose at frame 60.
    shift = grasp + [-0.0254, -0.0384, -0.0063]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.2361, 0.0262, -0.9714], degrees=10.68)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_lego_block_2_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 60–75.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 75.
    tilt = grasp + [0.0232, 0.0145, -0.0043]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7053, 0.6636, 0.2493], degrees=24.67)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def other_lego_block_3_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 75–90.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 90.
    shift = grasp + [0.024, 0.0941, 0.027]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5093, 0.8368, -0.2007], degrees=13.25)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_lego_block_4_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 90–105.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 105.
    shift = grasp + [-0.0375, 0.0311, -0.0243]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2507, 0.8375, -0.4856], degrees=18.99)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def perform():
    object_lego_block_1 = 'nearest'

    # Phase 4 · hands place yellow lego block on table
    held_position, held_wrist = other_lego_block_1_1(object_lego_block_1)

    # Phase 5 · hands disassemble blue and white lego blocks
    held_position, held_wrist = other_lego_block_2_1(object_lego_block_1, held_position, held_wrist)

    # Phase 6 · hands place blue lego block on table
    held_position, held_wrist = other_lego_block_3_1(object_lego_block_1, held_position, held_wrist)

    # Phase 7 · hands place green lego block on table
    held_position, held_wrist = other_lego_block_4_1(object_lego_block_1, held_position, held_wrist)


perform()
