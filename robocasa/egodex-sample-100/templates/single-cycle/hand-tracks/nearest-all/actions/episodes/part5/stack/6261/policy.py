import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_plush_toy_2_1(selected_object):
    # Right hand, source frames 12–36.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 12

    # Lift to the measured pose at frame 24.
    lift = grasp + [0.0751, -0.0226, 0.0623]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.6574, -0.3997, -0.6388], degrees=20.41)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 28.
    carry = grasp + [0.1135, -0.0265, 0.0604]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.6291, -0.3972, -0.6681], degrees=24.62)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 36.
    lower = grasp + [0.1226, -0.0254, 0.0251]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.6255, -0.2624, -0.7348], degrees=21.95)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.
    return lower, lower_wrist


def perform():
    object_plush_toy_1 = 'nearest'

    # Phase 1 · picks up plush toy from bed
    unresolved('carry', 'plush toy', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · places plush toy on top of box
    held_position, held_wrist = carry_plush_toy_2_1(object_plush_toy_1)


perform()
