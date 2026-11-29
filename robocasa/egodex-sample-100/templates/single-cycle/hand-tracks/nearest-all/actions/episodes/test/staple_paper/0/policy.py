import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_paper_5_1(selected_object):
    # Left hand, source frames 92–92.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 92
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def carry_paper_6_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 92–111.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 111.
    shift = grasp + [-0.0118, -0.0305, -0.0179]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.96, -0.0893, -0.2654], degrees=19.03)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def perform():
    object_paper_1 = 'nearest'

    # Phase 1 · Both hands pick up two sheets of paper from the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 3 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 4 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 5 · Both hands move the papers to the left side of the table.
    held_position, held_wrist = carry_paper_5_1(object_paper_1)
    raise RuntimeError('Phase 5: The approach supports a gripper closure. The proposed carry has no measured displacement here.')

    # Phase 6 · Both hands move the papers to the right side of the table.
    held_position, held_wrist = carry_paper_6_1(object_paper_1, held_position, held_wrist)
    raise RuntimeError('Phase 6: The second hand’s contribution is unresolved.')

    # Phase 7 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'Another acquisition requires a preceding measured release.')

    # Phase 8 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'Simultaneous two-hand contact needs coordinated control.')

    # Phase 9 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 10 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 11 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 12 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 13 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 14 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 15 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 16 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 17 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 18 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 19 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'Another acquisition requires a preceding measured release.')

    # Phase 20 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'Another acquisition requires a preceding measured release.')

    # Phase 21 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No preceding acquisition establishes this hold.')

    # Phase 22 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'Simultaneous two-hand contact needs coordinated control.')

    # Phase 23 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 24 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No preceding acquisition establishes this hold.')

    # Phase 25 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No preceding acquisition establishes this hold.')

    # Phase 26 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No preceding acquisition establishes this hold.')

    # Phase 27 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'Simultaneous two-hand contact needs coordinated control.')

    # Phase 28 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'Simultaneous two-hand contact needs coordinated control.')

    # Phase 29 · Both hands move the papers to the left side of the table.
    unresolved('carry', 'paper', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 30 · Both hands move the papers to the right side of the table.
    unresolved('carry', 'paper', 'none', 'No preceding acquisition establishes this hold.')

    # Phase 31 · Both hands move the papers to the left side
    unresolved('carry', 'paper', 'none', 'No preceding acquisition establishes this hold.')
    raise RuntimeError('Video proposal is incomplete or malformed')


perform()
