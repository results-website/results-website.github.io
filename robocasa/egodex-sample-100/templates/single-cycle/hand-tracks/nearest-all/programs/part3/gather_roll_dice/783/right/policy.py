import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 187–197.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 197.
    tilt = grasp + [0.0087, -0.0355, -0.0338]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9895, -0.1436, 0.0172], degrees=72.5)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
