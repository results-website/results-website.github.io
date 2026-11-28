import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 5–213.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 27.
    tilt = grasp + [0.0092, 0.0137, 0.0092]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.4649, -0.8849, -0.0292], degrees=151.23)
    goto_pose(tilt, tilt_wrist)

    # Return wrist to the measured pose at frame 213.
    return_wrist = grasp + [0.0644, 0.0079, -0.0604]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[0.4047, -0.9144, -0.0042], degrees=77.09)
    goto_pose(return_wrist, return_wrist_wrist)
    open_gripper()  # Estimated release at source frame 213
    withdraw = return_wrist + [-0.0113, -0.0066, -0.0044]
    goto_pose(withdraw, return_wrist_wrist)


perform(selected_object, held_position, held_wrist)
