import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_crayon_1_1(selected_object):
    # Right hand, source frames 9–9.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 9
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def carry_crayon_box_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 9–21.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 21.
    lift = grasp + [-0.0035, 0.1127, 0.09]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7901, 0.5031, 0.3502], degrees=47.49)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.
    return lift, lift_wrist


def carry_crayon_box_3_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 21–33.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Carry to the measured pose at frame 33.
    carry = grasp + [0.0007, 0.0312, 0.0204]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1422, -0.9721, -0.1866], degrees=37.63)
    goto_pose(carry, carry_wrist)
    # The observed interval ends with the object still near the hand.
    return carry, carry_wrist


def perform():
    object_crayon_1 = 'nearest'

    # Phase 1 · picks up crayon from paper
    held_position, held_wrist = carry_crayon_1_1(object_crayon_1)
    raise RuntimeError('Phase 1: The approach supports a gripper closure. The proposed carry has no measured displacement here.')

    # Phase 2 · picks up crayon box
    held_position, held_wrist = carry_crayon_box_2_1(object_crayon_1, held_position, held_wrist)

    # Phase 3 · places crayon box on bed
    held_position, held_wrist = carry_crayon_box_3_1(object_crayon_1, held_position, held_wrist)

    # Phase 4 · picks up crayon from box
    unresolved('carry', 'crayon', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 5 · places crayon on bed
    unresolved('carry', 'crayon', 'none', 'The proposed phase falls outside the recording.')


perform()
