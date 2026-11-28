import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 49–65.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 49

    # Lift to the measured pose at frame 65.
    lift = grasp + [0.0377, 0.0317, 0.0382]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7799, -0.3761, -0.5002], degrees=20.63)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
