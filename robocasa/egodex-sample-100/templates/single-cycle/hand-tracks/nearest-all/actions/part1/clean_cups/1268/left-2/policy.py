import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 91–122.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Rotate to the measured pose at frame 122.
    rotate = grasp + [0.0117, 0.009, 0.01]
    rotate_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4215, 0.9067, 0.0121], degrees=33.12)
    goto_pose(rotate, rotate_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
