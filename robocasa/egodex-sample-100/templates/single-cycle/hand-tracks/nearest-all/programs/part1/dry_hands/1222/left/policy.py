import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 35–51.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 35

    # Shift to the measured pose at frame 51.
    shift = grasp + [0.0747, 0.0146, -0.0438]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.5077, -0.1315, 0.8514], degrees=41.6)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
