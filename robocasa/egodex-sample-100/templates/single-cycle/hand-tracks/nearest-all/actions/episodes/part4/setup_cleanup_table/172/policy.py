import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_plate_1_1(selected_object):
    # Right hand, source frames 24–65.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24

    # Lift to the measured pose at frame 45.
    lift = grasp + [0.021, -0.0085, 0.085]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8043, 0.4985, -0.3234], degrees=38.72)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 50.
    carry = grasp + [-0.0061, 0.1392, 0.0904]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.9544, 0.2924, -0.0603], degrees=48.4)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 65.
    lower = grasp + [-0.0073, 0.283, -0.0565]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.8415, 0.068, -0.536], degrees=57.77)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 65
    withdraw = lower + [-0.0014, -0.0193, 0.0166]
    goto_pose(withdraw, lower_wrist)
    return lower, lower_wrist


def carry_cup_2_1(selected_object):
    # Right hand, source frames 90–114.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 90

    # Carry to the measured pose at frame 100.
    carry = grasp + [-0.0201, 0.1497, 0.0533]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.5868, -0.62, 0.5209], degrees=17.47)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 104.
    carry = grasp + [-0.0446, 0.2134, 0.0493]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.4943, -0.5332, 0.6866], degrees=21.32)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 114.
    lower = grasp + [-0.053, 0.2249, 0.014]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2117, -0.4382, 0.8736], degrees=20.93)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 114
    withdraw = lower + [-0.0517, -0.1553, 0.0348]
    goto_pose(withdraw, lower_wrist)
    return lower, lower_wrist


def carry_knife_4_1(selected_object):
    # Right hand, source frames 196–228.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 196

    # Shift to the measured pose at frame 228.
    shift = grasp + [0.0591, 0.0496, 0.0445]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.1117, -0.6457, -0.7554], degrees=15.13)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 228
    withdraw = shift + [-0.0059, 0.1156, 0.0834]
    goto_pose(withdraw, shift_wrist)
    return shift, shift_wrist


def perform():
    object_plate_1 = 'nearest'
    object_cup_2 = 'phase-cup'
    object_fork_3 = 'phase-fork'
    object_knife_4 = 'proposed-1'
    object_spoon_5 = 'proposed-2'
    object_napkin_6 = 'phase-napkin'

    # Phase 1 · picks up plate and moves it to the left side
    held_position, held_wrist = carry_plate_1_1(object_plate_1)

    # Phase 2 · picks up cup and places it on top of the plate
    held_position, held_wrist = carry_cup_2_1(object_cup_2)

    # Phase 3 · picks up fork and places it inside the cup
    unresolved('carry', 'fork', 'cup', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 4 · picks up knife and places it inside the cup
    held_position, held_wrist = carry_knife_4_1(object_knife_4)

    # Phase 5 · picks up spoon and places it inside the cup
    unresolved('carry', 'spoon', 'cup', 'The next acquisition overlaps the preceding measured contact.')

    # Phase 6 · folds the napkin in half
    unresolved('other', 'napkin', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 7 · folds the napkin again and smooths it out
    unresolved('other', 'napkin', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
