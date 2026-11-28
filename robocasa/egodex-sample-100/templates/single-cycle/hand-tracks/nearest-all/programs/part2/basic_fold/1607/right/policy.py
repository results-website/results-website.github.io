import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 131–154.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 131

    # Tilt to the measured pose at frame 154.
    tilt = grasp + [-0.0715, -0.0551, 0.1158]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6981, -0.63, -0.3402], degrees=78.92)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
