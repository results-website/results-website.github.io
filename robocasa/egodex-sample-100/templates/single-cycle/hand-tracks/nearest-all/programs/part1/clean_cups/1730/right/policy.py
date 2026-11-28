import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 20–299.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 20

    # Shift to the measured pose at frame 156.
    shift = grasp + [0.0655, -0.041, -0.0107]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.195, 0.9353, -0.2951], degrees=36.46)
    goto_pose(shift, shift_wrist)

    # Shift to the measured pose at frame 203.
    shift = grasp + [0.0176, -0.0164, 0.0229]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.4828, 0.5348, -0.6935], degrees=10.4)
    goto_pose(shift, shift_wrist)

    # Lower to the measured pose at frame 299.
    lower = grasp + [-0.012, 0.0249, -0.0721]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6221, 0.7358, 0.2675], degrees=51.52)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
