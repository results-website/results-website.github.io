import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 16–62.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 16

    # Lift to the measured pose at frame 47.
    lift = grasp + [-0.0251, 0.0142, 0.0441]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.1212, -0.512, 0.8504], degrees=21.04)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 62.
    lower = grasp + [-0.0251, 0.015, 0.0237]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2237, -0.0927, 0.9702], degrees=18.55)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
