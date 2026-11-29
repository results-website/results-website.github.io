import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 137–177.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Rotate to the measured pose at frame 177.
    rotate = grasp + [0.0342, 0.0071, -0.0063]
    rotate_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7251, 0.6529, -0.219], degrees=16.89)
    goto_pose(rotate, rotate_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
