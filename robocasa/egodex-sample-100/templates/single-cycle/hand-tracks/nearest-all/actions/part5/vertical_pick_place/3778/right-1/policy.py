import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 12–24.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 12

    # Lift to the measured pose at frame 24.
    lift = grasp + [0.0, -0.0057, 0.0108]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9776, -0.1552, 0.1424], degrees=10.96)
    goto_pose(lift, lift_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
