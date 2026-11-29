import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_screwdriver_2_1(selected_object):
    # Right hand, source frames 24–24.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def perform():
    object_screwdriver_1 = 'nearest'

    # Phase 1 · right hand picks up the screwdriver from the table
    unresolved('carry', 'screwdriver', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · right hand carries the screwdriver to the container
    held_position, held_wrist = carry_screwdriver_2_1(object_screwdriver_1)
    raise RuntimeError('Phase 2: The approach supports a gripper closure. The proposed carry has no measured displacement here.')

    # Phase 3 · right hand puts the screwdriver into the container
    unresolved('put down', 'screwdriver', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · right hand moves away from the container
    unresolved('other', 'none', 'none', 'The named object has no unique matching mask track.')


perform()
