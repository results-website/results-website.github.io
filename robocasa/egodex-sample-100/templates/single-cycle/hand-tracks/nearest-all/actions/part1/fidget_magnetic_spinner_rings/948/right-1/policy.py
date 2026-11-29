import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 25–472.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 25

    # Steady to the measured pose at frame 439.
    steady = grasp + [0.0458, -0.0979, 0.0661]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[0.545, -0.4803, -0.6872], degrees=21.94)
    goto_pose(steady, steady_wrist)
    open_gripper()  # Estimated release at source frame 472


perform(selected_object)
