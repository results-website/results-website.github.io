import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_blue_cup_1_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 172–233.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 203.
    lift = grasp + [-0.0109, -0.0234, 0.0337]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.5865, -0.7579, -0.2857], degrees=17.85)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 233.
    lower = grasp + [-0.0122, 0.008, -0.0462]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9102, 0.305, 0.28], degrees=18.39)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.
    return lower, lower_wrist


def carry_blue_cup_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 233–299.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 299.
    tilt = grasp + [-0.0263, 0.0091, -0.0103]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2494, 0.8008, 0.5445], degrees=21.69)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def perform(held_position, held_wrist):
    object_blue_cup_1 = 'nearest'

    # Phase 6 · carries blue cup to left side
    held_position, held_wrist = carry_blue_cup_1_1(object_blue_cup_1, held_position, held_wrist)

    # Phase 7 · places blue cup on table
    held_position, held_wrist = carry_blue_cup_2_1(object_blue_cup_1, held_position, held_wrist)


perform(held_position, held_wrist)
