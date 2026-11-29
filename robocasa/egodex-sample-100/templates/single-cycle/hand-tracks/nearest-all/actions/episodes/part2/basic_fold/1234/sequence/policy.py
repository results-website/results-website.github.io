import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_t_shirt_1_1(selected_object):
    # Left hand, source frames 58–66.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 58

    # Lift to the measured pose at frame 66.
    lift = grasp + [0.0875, -0.0104, 0.114]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5078, 0.7598, 0.406], degrees=33.5)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 66
    withdraw = lift + [0.0602, -0.0089, 0.1357]
    goto_pose(withdraw, lift_wrist)
    return lift, lift_wrist


def other_t_shirt_2_1(selected_object):
    # Left hand, source frames 102–109.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 102

    # Tilt to the measured pose at frame 109.
    tilt = grasp + [-0.0497, -0.0118, -0.0361]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.1863, -0.725, 0.6631], degrees=88.8)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 109
    withdraw = tilt + [0.048, -0.0144, -0.0152]
    goto_pose(withdraw, tilt_wrist)
    return tilt, tilt_wrist


def perform():
    object_t_shirt_1 = 'nearest'

    # Phase 2 · unfolds the t-shirt
    held_position, held_wrist = other_t_shirt_1_1(object_t_shirt_1)

    # Phase 3 · spreads out the t-shirt on the bed
    held_position, held_wrist = other_t_shirt_2_1(object_t_shirt_1)


perform()
