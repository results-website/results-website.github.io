import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_key_1_1(selected_object):
    # Right hand, source frames 12–15.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 12

    # Lower to the measured pose at frame 15.
    lower = grasp + [-0.0006, 0.0073, -0.0226]
    goto_pose(lower, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return lower, grasp_wrist


def perform():
    object_key_1 = 'nearest'

    # Phase 1 · right hand picks up the key from the bedsheet
    held_position, held_wrist = carry_key_1_1(object_key_1)

    # Phase 2 · right hand picks up the padlock from the bedsheet
    unresolved('carry', 'padlock', 'none', 'Distinct proposed object names resolve to one mask. The object switch needs separate tracks.')

    # Phase 3 · both hands hold the padlock and try to open it
    unresolved('operate_fixture', 'padlock', 'none', 'Distinct proposed object names resolve to one mask. The object switch needs separate tracks.')

    # Phase 4 · right hand picks up the key from the bedsheet
    unresolved('carry', 'key', 'none', 'The near hand did not translate 2 cm.')


perform()
