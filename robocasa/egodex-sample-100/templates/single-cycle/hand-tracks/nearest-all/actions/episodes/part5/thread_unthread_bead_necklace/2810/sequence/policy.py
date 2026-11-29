import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_string_1_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 261–284.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 284.
    steady = grasp + [0.0058, -0.0072, -0.0057]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8634, 0.2596, -0.4326], degrees=10.75)
    goto_pose(steady, steady_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, steady_wrist


def other_string_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 284–295.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 295.
    steady = grasp + [0.0019, -0.0011, -0.0015]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def perform(held_position, held_wrist):
    object_string_1 = 'nearest'

    # Phase 9 · pulls string tight again
    held_position, held_wrist = other_string_1_1(object_string_1, held_position, held_wrist)

    # Phase 10 · pulls string tight again
    held_position, held_wrist = other_string_2_1(object_string_1, held_position, held_wrist)


perform(held_position, held_wrist)
