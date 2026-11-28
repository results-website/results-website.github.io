import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 89–92.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 89

    # Lower to the measured pose at frame 92.
    lower = grasp + [-0.0016, -0.0017, -0.0209]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.7159, 0.6366, -0.2867], degrees=10.6)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
