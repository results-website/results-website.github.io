import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_yellow_block_2_1(selected_object):
    # Right hand, source frames 33–43.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 33

    # Lower to the measured pose at frame 43.
    lower = grasp + [0.0069, -0.0045, -0.0286]
    goto_pose(lower, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return lower, grasp_wrist


def carry_yellow_block_3_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 43–70.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 54.
    lift = grasp + [-0.0034, 0.0541, 0.0649]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.5593, -0.5252, 0.6414], degrees=12.3)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 59.
    carry = grasp + [-0.0182, 0.1008, 0.0633]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.3752, -0.4543, 0.808], degrees=17.7)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 70.
    lower = grasp + [-0.0329, 0.1197, 0.0202]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.0742, -0.3065, 0.949], degrees=21.96)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 70
    withdraw = lower + [0.0063, -0.0438, 0.0435]
    goto_pose(withdraw, lower_wrist)
    return lower, lower_wrist


def perform():
    object_yellow_block_1 = 'nearest'

    # Phase 1 · The right hand picks up a small white toy car from the red surface.
    unresolved('carry', 'toy car', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · The right hand picks up a yellow block from the red surface.
    held_position, held_wrist = carry_yellow_block_2_1(object_yellow_block_1)

    # Phase 3 · The right hand places the yellow block onto the blue plate.
    held_position, held_wrist = carry_yellow_block_3_1(object_yellow_block_1, held_position, held_wrist)

    # Phase 4 · The right hand releases the yellow block after placing it on the plate.
    unresolved('other', 'none', 'none', 'The named object has no unique matching mask track.')


perform()
