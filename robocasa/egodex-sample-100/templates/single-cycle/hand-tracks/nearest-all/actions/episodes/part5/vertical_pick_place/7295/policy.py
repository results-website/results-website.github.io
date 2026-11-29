import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_green_toy_2_1(selected_object):
    # Right hand, source frames 55–67.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 55

    # Shift to the measured pose at frame 67.
    shift = grasp + [-0.0096, 0.0215, 0.0159]
    goto_pose(shift, grasp_wrist)
    open_gripper()  # Estimated release at source frame 67
    withdraw = shift + [-0.0871, 0.0558, -0.0741]
    goto_pose(withdraw, grasp_wrist)
    return shift, grasp_wrist


def perform():
    object_green_toy_1 = 'nearest'

    # Phase 1 · right hand moves toward green toy, grasps it, lifts it slightly
    unresolved('other', 'green toy', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · right hand carries green toy to container and places it inside
    held_position, held_wrist = carry_green_toy_2_1(object_green_toy_1)


perform()
