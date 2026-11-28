import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 132–289.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 132

    # Shift to the measured pose at frame 282.
    shift = grasp + [0.0461, 0.0413, -0.0187]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4947, 0.859, 0.1318], degrees=54.76)
    goto_pose(shift, shift_wrist)

    # Return wrist to the measured pose at frame 289.
    return_wrist = grasp + [0.0513, 0.0435, -0.017]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0038, 0.7183, 0.6957], degrees=31.89)
    goto_pose(return_wrist, return_wrist_wrist)
    open_gripper()  # Estimated release at source frame 289
    withdraw = return_wrist + [0.0326, 0.0508, -0.012]
    goto_pose(withdraw, return_wrist_wrist)


perform(selected_object)
