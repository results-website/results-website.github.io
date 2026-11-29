import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_book_5_1(selected_object):
    # Right hand, source frames 272–299.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 272

    # Shift to the measured pose at frame 299.
    shift = grasp + [-0.0132, 0.0822, 0.0066]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.54, 0.1255, 0.8323], degrees=18.41)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def carry_book_6_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 299–385.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Carry to the measured pose at frame 349.
    carry = grasp + [0.0178, -0.223, 0.0443]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.4994, 0.266, -0.8245], degrees=67.98)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 355.
    carry = grasp + [0.0164, -0.2434, 0.0452]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.5733, 0.3676, -0.7323], degrees=67.04)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 385.
    carry = grasp + [0.0581, -0.1867, 0.0146]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.4613, 0.0254, -0.8869], degrees=69.29)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 385
    withdraw = carry + [-0.0544, -0.008, 0.0014]
    goto_pose(withdraw, carry_wrist)
    return carry, carry_wrist


def perform():
    object_book_1 = 'nearest'

    # Phase 1 · Hand picks up blue book and rotates it to show spine.
    unresolved('carry', 'book', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · Hand places blue book upright on shelf.
    unresolved('carry', 'book', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 3 · Hand picks up red book and rotates it to show spine.
    unresolved('carry', 'book', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 4 · Hand places red book upright next to blue book.
    unresolved('carry', 'book', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 5 · Hand picks up green book and rotates it to show spine.
    held_position, held_wrist = carry_book_5_1(object_book_1)

    # Phase 6 · Hand places green book upright next to red and blue books.
    held_position, held_wrist = carry_book_6_1(object_book_1, held_position, held_wrist)


perform()
