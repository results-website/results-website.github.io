import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 269–284.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 284.
    steady = grasp + [0.0017, -0.0032, -0.0075]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[0.9949, -0.0902, 0.0443], degrees=12.87)
    goto_pose(steady, steady_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
