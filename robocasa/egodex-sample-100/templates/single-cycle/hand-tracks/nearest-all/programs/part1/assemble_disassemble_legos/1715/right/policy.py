import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 21–67.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 21

    # Lift to the measured pose at frame 67.
    lift = grasp + [-0.0306, 0.0386, 0.0456]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.5777, -0.4592, 0.6749], degrees=22.02)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 67
    withdraw = lift + [-0.0168, 0.0192, 0.0326]
    goto_pose(withdraw, lift_wrist)


perform(selected_object)
