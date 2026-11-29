import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 30–75.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 30

    # Lift to the measured pose at frame 45.
    lift = grasp + [-0.0207, -0.0342, 0.118]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.5688, -0.8008, -0.1877], degrees=25.74)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 50.
    carry = grasp + [-0.0239, -0.0798, 0.1179]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.5207, -0.79, -0.3237], degrees=27.4)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 75.
    lower = grasp + [-0.0032, -0.136, -0.0482]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.0921, 0.0348, -0.9951], degrees=16.94)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 75
    withdraw = lower + [-0.0743, -0.0065, 0.0876]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
