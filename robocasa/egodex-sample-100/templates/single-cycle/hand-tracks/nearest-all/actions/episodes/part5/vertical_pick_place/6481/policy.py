import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_rubber_duck_2_1(selected_object):
    # Right hand, source frames 31–37.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 31

    # Shift to the measured pose at frame 37.
    shift = grasp + [0.0594, -0.0338, 0.0035]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.3579, -0.662, -0.6585], degrees=14.3)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 37
    withdraw = shift + [-0.0296, 0.0179, 0.0133]
    goto_pose(withdraw, shift_wrist)
    return shift, shift_wrist


def perform():
    object_rubber_duck_1 = 'nearest'

    # Phase 1 · picks up rubber duck
    unresolved('carry', 'rubber duck', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · carries duck to container
    held_position, held_wrist = carry_rubber_duck_2_1(object_rubber_duck_1)

    # Phase 3 · releases duck into water
    unresolved('other', 'rubber duck', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
