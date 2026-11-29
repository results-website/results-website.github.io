import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 10–41.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 10

    # Lift to the measured pose at frame 41.
    lift = grasp + [0.0038, -0.015, 0.0702]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7642, 0.4325, 0.4784], degrees=61.27)
    goto_pose(lift, lift_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
