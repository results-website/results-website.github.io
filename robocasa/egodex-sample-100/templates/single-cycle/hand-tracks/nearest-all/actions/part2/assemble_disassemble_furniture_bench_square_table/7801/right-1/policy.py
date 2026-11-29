import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 27–54.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 27

    # Lift to the measured pose at frame 54.
    lift = grasp + [0.0713, 0.1537, 0.0896]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3278, 0.1633, 0.9305], degrees=47.28)
    goto_pose(lift, lift_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
