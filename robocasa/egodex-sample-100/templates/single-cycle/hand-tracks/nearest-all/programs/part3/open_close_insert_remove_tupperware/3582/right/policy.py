import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–123.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 123.
    steady = grasp + [0.0129, -0.0038, -0.0034]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7906, -0.0671, -0.6086], degrees=9.23)
    goto_pose(steady, steady_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
