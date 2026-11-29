import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 137–152.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 152.
    lower = grasp + [0.0437, 0.0219, -0.1444]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1355, 0.9688, 0.2075], degrees=17.5)
    goto_pose(lower, lower_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
