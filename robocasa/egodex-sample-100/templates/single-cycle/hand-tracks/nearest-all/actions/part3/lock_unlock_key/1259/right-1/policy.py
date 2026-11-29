import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 12–45.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 12

    # Rotate to the measured pose at frame 45.
    rotate = grasp + [-0.0232, -0.0126, 0.016]
    rotate_wrist = turn_from_grasp(grasp_wrist, axis=[0.5663, 0.7314, 0.38], degrees=42.34)
    goto_pose(rotate, rotate_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
