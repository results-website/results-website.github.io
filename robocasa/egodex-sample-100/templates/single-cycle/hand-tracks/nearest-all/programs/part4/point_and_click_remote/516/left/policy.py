import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–299.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 227.
    tilt = grasp + [0.0357, 0.0298, -0.0224]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8976, 0.3383, -0.2826], degrees=95.47)
    goto_pose(tilt, tilt_wrist)

    # Return wrist to the measured pose at frame 299.
    return_wrist = grasp + [0.036, 0.0299, -0.019]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9719, 0.2097, -0.1073], degrees=59.19)
    goto_pose(return_wrist, return_wrist_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
