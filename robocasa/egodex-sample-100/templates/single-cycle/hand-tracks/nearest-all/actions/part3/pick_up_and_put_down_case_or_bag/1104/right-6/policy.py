import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 269–284.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 284.
    lift = grasp + [-0.0628, 0.01, 0.219]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.0869, -0.9885, 0.1238], degrees=23.26)
    goto_pose(lift, lift_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
