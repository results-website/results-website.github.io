import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_shirt_1_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 23–39.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 34.
    lower = grasp + [-0.0239, 0.0849, -0.0808]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8885, 0.3266, 0.3223], degrees=55.82)
    goto_pose(lower, lower_wrist)

    # Lift to the measured pose at frame 39.
    lift = grasp + [0.014, 0.0902, -0.0207]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9504, 0.0659, 0.3041], degrees=32.0)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.
    return lift, lift_wrist


def perform(held_position, held_wrist):
    object_shirt_1 = 'nearest'

    # Phase 1 · picks up crumpled shirt from table
    held_position, held_wrist = carry_shirt_1_1(object_shirt_1, held_position, held_wrist)
    raise RuntimeError('Phase 1: The second hand’s contribution is unresolved.')

    # Phase 2 · unfolds shirt on table
    unresolved('other', 'shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · lays shirt flat on table
    unresolved('other', 'shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · folds shirt lengthwise
    unresolved('other', 'shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 5 · folds shirt widthwise
    unresolved('other', 'shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 6 · tucks in ends of folded shirt
    unresolved('other', 'shirt', 'none', 'The proposed effect has no grounded execution primitive.')


perform(held_position, held_wrist)
