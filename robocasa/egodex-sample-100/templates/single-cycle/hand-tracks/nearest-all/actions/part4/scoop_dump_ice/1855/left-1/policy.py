import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 48–54.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 54.
    lift = grasp + [0.0141, 0.0303, 0.0407]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3115, -0.8786, 0.3619], degrees=14.48)
    goto_pose(lift, lift_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
