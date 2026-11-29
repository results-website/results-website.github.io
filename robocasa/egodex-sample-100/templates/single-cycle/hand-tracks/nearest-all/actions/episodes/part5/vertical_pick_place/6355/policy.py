import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_coffee_lid_2_1(selected_object):
    # Right hand, source frames 36–57.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 36

    # Lift to the measured pose at frame 57.
    lift = grasp + [0.0063, 0.021, 0.1196]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8988, -0.2598, 0.353], degrees=15.66)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.
    return lift, lift_wrist


def carry_coffee_lid_3_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 57–60.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 60.
    lift = grasp + [0.0397, -0.0062, 0.0333]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1108, -0.4959, -0.8613], degrees=9.11)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 60
    withdraw = lift + [0.0773, -0.013, -0.0304]
    goto_pose(withdraw, lift_wrist)
    return lift, lift_wrist


def perform():
    object_coffee_lid_1 = 'nearest'

    # Phase 1 · hands hover over objects on table
    unresolved('other', 'coffee lid', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · right hand picks up coffee lid
    held_position, held_wrist = carry_coffee_lid_2_1(object_coffee_lid_1)

    # Phase 3 · right hand carries coffee lid to container
    held_position, held_wrist = carry_coffee_lid_3_1(object_coffee_lid_1, held_position, held_wrist)

    # Phase 4 · right hand puts coffee lid inside container
    unresolved('other', 'coffee lid', 'container', 'The proposed effect has no grounded execution primitive.')


perform()
