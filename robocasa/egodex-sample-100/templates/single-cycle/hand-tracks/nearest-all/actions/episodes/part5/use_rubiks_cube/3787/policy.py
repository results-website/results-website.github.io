import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_rubik_s_cube_1_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–6.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 6.
    shift = grasp + [-0.0367, -0.0299, -0.0033]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.3157, 0.0597, -0.947], degrees=22.46)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def perform(held_position, held_wrist):
    object_rubik_s_cube_1 = 'nearest'

    # Phase 1 · Person picks up the Rubik's cube.
    held_position, held_wrist = carry_rubik_s_cube_1_1(object_rubik_s_cube_1, held_position, held_wrist)
    raise RuntimeError('Phase 1: The second hand’s contribution is unresolved.')

    # Phase 2 · Person manipulates the Rubik's cube with both hands.
    unresolved('other', "Rubik's cube", 'none', 'The proposed effect has no grounded execution primitive.')


perform(held_position, held_wrist)
