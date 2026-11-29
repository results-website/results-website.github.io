import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 18–48.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 18

    # Rotate to the measured pose at frame 48.
    rotate = grasp + [-0.0341, 0.0586, -0.0529]
    rotate_wrist = turn_from_grasp(grasp_wrist, axis=[0.6308, -0.7571, 0.1698], degrees=21.15)
    goto_pose(rotate, rotate_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
