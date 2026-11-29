import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_bottle_2_1(selected_object):
    # Right hand, source frames 27–54.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 27

    # Shift to the measured pose at frame 54.
    shift = grasp + [0.0707, 0.1532, 0.0897]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3278, 0.1633, 0.9305], degrees=47.28)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 54
    withdraw = shift + [0.0069, 0.0061, 0.005]
    goto_pose(withdraw, shift_wrist)
    return shift, shift_wrist


def perform():
    object_bottle_1 = 'nearest'

    # Phase 1 · Person picks up the bottle from the bed.
    unresolved('carry', 'bottle', 'none', 'The near hand did not translate 2 cm.')

    # Phase 2 · Person places the bottle inside the box.
    held_position, held_wrist = carry_bottle_2_1(object_bottle_1)


perform()
