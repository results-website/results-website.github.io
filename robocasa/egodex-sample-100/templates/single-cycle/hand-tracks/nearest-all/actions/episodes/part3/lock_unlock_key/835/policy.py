import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_padlock_1_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–15.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 15.
    shift = grasp + [-0.0431, -0.0044, -0.0092]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.246, 0.4419, -0.8627], degrees=20.93)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def perform(held_position, held_wrist):
    object_padlock_1 = 'nearest'

    # Phase 1 · Both hands move toward the padlock and key on the bed.
    held_position, held_wrist = carry_padlock_1_1(object_padlock_1, held_position, held_wrist)
    raise RuntimeError('Phase 1: The second hand’s contribution is unresolved.')

    # Phase 2 · Right hand picks up the key.
    unresolved('carry', 'key', 'padlock', 'The named object has no unique matching mask track.')

    # Phase 3 · Left hand holds the padlock steady while right hand prepares to insert the key.
    unresolved('carry', 'padlock', 'none', 'The near hand did not translate 2 cm.')

    # Phase 4 · Right hand inserts the key into the padlock.
    unresolved('operate_fixture', 'key', 'padlock', 'The named object has no unique matching mask track.')

    # Phase 5 · Right hand turns the key in the padlock.
    unresolved('operate_fixture', 'key', 'padlock', 'The named object has no unique matching mask track.')

    # Phase 6 · Right hand continues turning the key in the padlock.
    unresolved('operate_fixture', 'key', 'padlock', 'The named object has no unique matching mask track.')

    # Phase 7 · Right hand keeps turning the key in the padlock.
    unresolved('operate_fixture', 'key', 'padlock', 'The named object has no unique matching mask track.')

    # Phase 8 · Right hand continues turning the key in the padlock.
    unresolved('operate_fixture', 'key', 'padlock', 'The named object has no unique matching mask track.')

    # Phase 9 · Right hand keeps turning the key in the padlock.
    unresolved('operate_fixture', 'key', 'padlock', 'The named object has no unique matching mask track.')

    # Phase 10 · Both hands move away from the padlock and key on the bed.
    unresolved('carry', 'padlock', 'none', 'The hand track has an unrepresented gap since the preceding motion.')


perform(held_position, held_wrist)
