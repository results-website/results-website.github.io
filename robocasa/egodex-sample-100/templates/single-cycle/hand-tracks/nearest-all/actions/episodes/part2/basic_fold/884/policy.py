import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_t_shirt_1_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 17–34.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 34.
    lift = grasp + [-0.0798, -0.0935, 0.1781]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0655, -0.0523, -0.9965], degrees=41.07)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.
    return lift, lift_wrist


def perform(held_position, held_wrist):
    object_t_shirt_1 = 'nearest'

    # Phase 1 · picks up the t-shirt from the bed
    held_position, held_wrist = carry_t_shirt_1_1(object_t_shirt_1, held_position, held_wrist)
    raise RuntimeError('Phase 1: The second hand’s contribution is unresolved.')

    # Phase 2 · turns the t-shirt over to show the front side
    unresolved('turn', 't-shirt', 'none', 'Simultaneous two-hand contact needs coordinated control.')

    # Phase 3 · lays the t-shirt flat on the bed
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · folds the right sleeve of the t-shirt inward
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 5 · folds the left sleeve of the t-shirt inward
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 6 · folds the bottom hem of the t-shirt upward
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 7 · folds the top part of the t-shirt downward to create a compact rectangle
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')


perform(held_position, held_wrist)
