import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_shopping_bag_1_1(selected_object):
    # Right hand, source frames 10–10.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 10
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def carry_shopping_bag_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 10–41.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 41.
    lift = grasp + [0.0021, -0.0097, 0.0591]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7642, 0.4325, 0.4784], degrees=61.27)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 41
    withdraw = lift + [-0.0099, -0.0194, 0.0158]
    goto_pose(withdraw, lift_wrist)
    return lift, lift_wrist


def perform():
    object_shopping_bag_1 = 'nearest'

    # Phase 1 · picks up the shopping bag by its handles
    held_position, held_wrist = carry_shopping_bag_1_1(object_shopping_bag_1)

    # Phase 2 · lifts and slightly rotates the shopping bag
    held_position, held_wrist = carry_shopping_bag_2_1(object_shopping_bag_1, held_position, held_wrist)


perform()
