import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_apple_1_1(selected_object):
    # Right hand, source frames 13–17.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 13

    # Lower to the measured pose at frame 17.
    lower = grasp + [0.0435, 0.021, -0.0334]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7107, 0.654, -0.2592], degrees=23.61)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 17
    withdraw = lower + [0.0705, 0.0133, -0.0371]
    goto_pose(withdraw, lower_wrist)
    return lower, lower_wrist


def perform():
    object_apple_1 = 'nearest'

    # Phase 1 · Hand picks up an apple from a basket and places it on a plate.
    held_position, held_wrist = carry_apple_1_1(object_apple_1)

    # Phase 2 · Hand picks up some lettuce from a basket.
    unresolved('carry', 'lettuce', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Hand picks up a carrot from a basket and places it on a plate.
    unresolved('carry', 'carrot', 'plate', 'Distinct proposed object names resolve to one mask. The object switch needs separate tracks.')

    # Phase 4 · Hand picks up a banana from a basket and places it on a plate.
    unresolved('carry', 'banana', 'plate', 'Distinct proposed object names resolve to one mask. The object switch needs separate tracks.')

    # Phase 5 · Hand picks up a piece of bread from a basket and places it on a plate.
    unresolved('carry', 'bread', 'plate', 'The named object has no unique matching mask track.')

    # Phase 6 · Hand picks up another banana from a basket and places it on a plate.
    unresolved('carry', 'banana', 'plate', 'Distinct proposed object names resolve to one mask. The object switch needs separate tracks.')


perform()
