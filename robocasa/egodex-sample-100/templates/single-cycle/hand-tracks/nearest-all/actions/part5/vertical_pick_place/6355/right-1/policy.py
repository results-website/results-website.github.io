import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 36–60.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 36

    # Lift to the measured pose at frame 60.
    lift = grasp + [0.0529, 0.0158, 0.1667]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7937, -0.5988, -0.107], degrees=15.8)
    goto_pose(lift, lift_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
