import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–51.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 51.
    shift = grasp + [0.0086, 0.0395, -0.0089]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7398, -0.1071, -0.6643], degrees=50.06)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 51
    withdraw = shift + [0.0331, 0.0634, -0.0525]
    goto_pose(withdraw, shift_wrist)


perform(selected_object, held_position, held_wrist)
