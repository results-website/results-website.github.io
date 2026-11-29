import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_lego_block_9_1(selected_object):
    # Right hand, source frames 194–205.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 194

    # Lift to the measured pose at frame 205.
    lift = grasp + [0.0357, -0.1212, 0.0902]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7019, -0.3264, -0.6331], degrees=32.6)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.
    return lift, lift_wrist


def carry_lego_blocks_10_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 205–220.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 220.
    lower = grasp + [-0.0076, -0.0529, -0.1535]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6117, 0.7881, 0.0681], degrees=59.8)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.
    return lower, lower_wrist


def perform():
    object_lego_block_1 = 'nearest'

    # Phase 1 · Person picks up the Lego block with both hands.
    unresolved('carry', 'Lego block', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · Person holds the Lego block with their right hand.
    unresolved('carry', 'Lego block', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 3 · Person carries the Lego block with their right hand.
    unresolved('carry', 'Lego block', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 4 · Person carries the Lego block with their right hand.
    unresolved('carry', 'Lego block', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 5 · Person carries the Lego block with their right hand.
    unresolved('carry', 'Lego block', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 6 · Person carries the Lego block with their right hand.
    unresolved('carry', 'Lego block', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 7 · Person carries the Lego block with their right hand.
    unresolved('carry', 'Lego block', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 8 · Person carries the Lego block with their right hand.
    unresolved('carry', 'Lego block', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 9 · Person carries the Lego block with their right hand.
    held_position, held_wrist = carry_lego_block_9_1(object_lego_block_1)

    # Phase 10 · Person carries the Lego blocks with both hands.
    held_position, held_wrist = carry_lego_blocks_10_1(object_lego_block_1, held_position, held_wrist)
    raise RuntimeError('Phase 10: The second hand’s contribution is unresolved.')


perform()
