import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_power_strip_1_1(selected_object):
    # Left hand, source frames 18–21.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 18

    # Steady to the measured pose at frame 21.
    steady = grasp + [-0.0007, -0.002, -0.0039]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 21
    withdraw = steady + [-0.0194, 0.0668, 0.1725]
    goto_pose(withdraw, grasp_wrist)
    return steady, grasp_wrist


def other_power_strip_2_1(selected_object):
    # Left hand, source frames 43–71.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 43

    # Lift to the measured pose at frame 71.
    lift = grasp + [-0.0562, 0.0137, 0.2314]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6362, -0.7699, 0.049], degrees=51.62)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.
    return lift, lift_wrist


def perform():
    object_power_strip_1 = 'nearest'

    # Phase 1 · adjusts position of power strip on bed
    held_position, held_wrist = other_power_strip_1_1(object_power_strip_1)

    # Phase 2 · unplugs white plug from power strip
    held_position, held_wrist = other_power_strip_2_1(object_power_strip_1)


perform()
