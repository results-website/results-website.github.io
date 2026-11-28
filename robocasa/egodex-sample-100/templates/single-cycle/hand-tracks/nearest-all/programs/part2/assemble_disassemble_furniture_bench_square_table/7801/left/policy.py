import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–54.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 54.
    shift = grasp + [0.0709, -0.0274, 0.0043]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7116, -0.3234, 0.6237], degrees=19.01)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 54
    withdraw = shift + [-0.0, -0.0002, -0.0007]
    goto_pose(withdraw, shift_wrist)


perform(selected_object, held_position, held_wrist)
