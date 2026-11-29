import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 137–182.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 167.
    lower = grasp + [0.0023, 0.0113, -0.1418]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9991, 0.0177, 0.0396], degrees=30.59)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 182


perform(selected_object, held_position, held_wrist)
