import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–294.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 124.
    lift = grasp + [0.0076, 0.0373, 0.0626]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8978, 0.3438, 0.2752], degrees=24.93)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 294.
    lower = grasp + [-0.0805, -0.0118, -0.0185]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.7283, -0.5406, -0.421], degrees=34.46)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
