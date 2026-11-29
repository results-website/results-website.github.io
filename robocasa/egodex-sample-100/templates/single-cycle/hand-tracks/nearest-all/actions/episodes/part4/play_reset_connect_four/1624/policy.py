import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_red_disc_2_1(selected_object):
    # Left hand, source frames 24–24.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def carry_yellow_disc_3_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 24–37.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 37.
    shift = grasp + [0.0191, -0.0122, -0.0164]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1381, -0.8985, -0.4166], degrees=17.02)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def perform():
    object_yellow_disc_1 = 'nearest'

    # Phase 1 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place a red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    held_position, held_wrist = carry_red_disc_2_1(object_yellow_disc_1)
    raise RuntimeError('Phase 2: The approach supports a gripper closure. The proposed carry has no measured displacement here.')

    # Phase 3 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    held_position, held_wrist = carry_yellow_disc_3_1(object_yellow_disc_1, held_position, held_wrist)
    raise RuntimeError('Phase 3: The second hand’s contribution is unresolved.')

    # Phase 4 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The near hand did not translate 2 cm.')

    # Phase 5 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The near hand did not translate 2 cm.')

    # Phase 6 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The near hand did not translate 2 cm.')

    # Phase 7 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The near hand did not translate 2 cm.')

    # Phase 8 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The near hand did not translate 2 cm.')

    # Phase 9 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The near hand did not translate 2 cm.')

    # Phase 10 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 11 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 12 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 13 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 14 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 15 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 16 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 17 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 18 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 19 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 20 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    unresolved('carry', 'red disc', 'connect four board', 'The proposed phase falls outside the recording.')

    # Phase 21 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    unresolved('carry', 'yellow disc', 'connect four board', 'The proposed phase falls outside the recording.')
    raise RuntimeError('Video proposal is incomplete or malformed')


perform()
