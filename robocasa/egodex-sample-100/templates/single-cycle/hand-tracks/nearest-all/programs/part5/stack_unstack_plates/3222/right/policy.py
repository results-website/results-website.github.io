import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 67–76.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 67

    # Lift to the measured pose at frame 76.
    lift = grasp + [-0.0166, 0.0272, 0.0261]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8585, -0.3217, 0.3993], degrees=9.02)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
