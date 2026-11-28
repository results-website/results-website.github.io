import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 60–129.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 60

    # Lower to the measured pose at frame 129.
    lower = grasp + [-0.1142, -0.0078, -0.1833]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2325, 0.7801, 0.5808], degrees=25.89)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
