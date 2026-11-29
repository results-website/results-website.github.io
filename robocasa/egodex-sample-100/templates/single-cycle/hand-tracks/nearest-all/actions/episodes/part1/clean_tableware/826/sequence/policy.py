import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_sponge_1_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–10.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 10.
    steady = grasp + [-0.0, -0.0002, -0.0004]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_sponge_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 10–35.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 35.
    shift = grasp + [0.0014, -0.0114, 0.0185]
    goto_pose(shift, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, grasp_wrist


def other_sponge_3_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 35–61.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 61.
    shift = grasp + [-0.0243, 0.0233, 0.0136]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.1067, -0.6399, 0.761], degrees=13.88)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_sponge_4_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 61–91.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 91.
    shift = grasp + [0.0301, -0.042, -0.008]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.4852, 0.5602, -0.6714], degrees=17.62)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_sponge_5_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 91–122.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 122.
    shift = grasp + [-0.0106, 0.0227, -0.0009]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.501, -0.1166, 0.8575], degrees=10.38)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_sponge_6_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 122–152.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 152.
    steady = grasp + [-0.0052, 0.003, 0.0049]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_sponge_7_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 152–182.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 182.
    steady = grasp + [-0.0008, 0.0074, -0.0043]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_sponge_8_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 182–213.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 213.
    shift = grasp + [0.0138, -0.0291, 0.0116]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7177, 0.1049, -0.6884], degrees=14.02)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_sponge_9_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 213–243.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 229.
    shift = grasp + [-0.0305, 0.0408, -0.0036]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3478, -0.5236, 0.7777], degrees=16.21)
    goto_pose(shift, shift_wrist)

    # Shift to the measured pose at frame 243.
    shift = grasp + [0.0048, -0.0117, 0.0001]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9551, 0.2735, -0.1136], degrees=9.95)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_sponge_10_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 243–269.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 269.
    steady = grasp + [0.001, 0.01, -0.0135]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9984, -0.0326, 0.0471], degrees=8.27)
    goto_pose(steady, steady_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, steady_wrist


def perform(held_position, held_wrist):
    object_sponge_1 = 'nearest'

    # Phase 1 · holds sponge with right hand, moves it slightly to adjust grip
    held_position, held_wrist = carry_sponge_1_1(object_sponge_1, held_position, held_wrist)

    # Phase 2 · rotates sponge slightly while holding it
    held_position, held_wrist = other_sponge_2_1(object_sponge_1, held_position, held_wrist)

    # Phase 3 · continues rotating sponge slowly
    held_position, held_wrist = other_sponge_3_1(object_sponge_1, held_position, held_wrist)

    # Phase 4 · keeps rotating sponge gently
    held_position, held_wrist = other_sponge_4_1(object_sponge_1, held_position, held_wrist)

    # Phase 5 · maintains slow rotation of sponge
    held_position, held_wrist = other_sponge_5_1(object_sponge_1, held_position, held_wrist)

    # Phase 6 · continues gentle rotation of sponge
    held_position, held_wrist = other_sponge_6_1(object_sponge_1, held_position, held_wrist)

    # Phase 7 · keeps rotating sponge at steady pace
    held_position, held_wrist = other_sponge_7_1(object_sponge_1, held_position, held_wrist)

    # Phase 8 · continues slow rotation of sponge
    held_position, held_wrist = other_sponge_8_1(object_sponge_1, held_position, held_wrist)

    # Phase 9 · maintains consistent rotation of sponge
    held_position, held_wrist = other_sponge_9_1(object_sponge_1, held_position, held_wrist)

    # Phase 10 · finishes rotating sponge, holds steady position
    held_position, held_wrist = other_sponge_10_1(object_sponge_1, held_position, held_wrist)


perform(held_position, held_wrist)
