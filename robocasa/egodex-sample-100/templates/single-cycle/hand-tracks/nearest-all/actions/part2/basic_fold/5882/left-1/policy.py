import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 23–69.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 23

    # Lift to the measured pose at frame 69.
    lift = grasp + [-0.0789, 0.0941, 0.1715]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.146, -0.9731, -0.178], degrees=46.23)
    goto_pose(lift, lift_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
