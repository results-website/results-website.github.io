import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 233–269.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 269.
    translate = grasp + [-0.0328, 0.0125, -0.0134]
    translate_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3028, 0.6115, 0.731], degrees=17.07)
    goto_pose(translate, translate_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
