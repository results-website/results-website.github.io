import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–248.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 240.
    shift = grasp + [-0.0637, -0.0222, -0.0136]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9005, 0.3018, -0.313], degrees=63.1)
    goto_pose(shift, shift_wrist)

    # Return wrist to the measured pose at frame 248.
    return_wrist = grasp + [-0.0442, -0.0043, 0.009]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[0.8846, 0.1719, -0.4335], degrees=31.7)
    goto_pose(return_wrist, return_wrist_wrist)
    open_gripper()  # Estimated release at source frame 248
    withdraw = return_wrist + [0.0083, 0.005, -0.0053]
    goto_pose(withdraw, return_wrist_wrist)


perform(selected_object, held_position, held_wrist)
