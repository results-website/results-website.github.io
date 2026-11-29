import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 36–64.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 52.
    translate = grasp + [0.0056, 0.027, 0.0351]
    translate_wrist = turn_from_grasp(grasp_wrist, axis=[0.6318, -0.5536, 0.5425], degrees=9.84)
    goto_pose(translate, translate_wrist)

    # Lower to the measured pose at frame 64.
    lower = grasp + [-0.0298, 0.1217, 0.0066]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.1054, -0.2967, 0.9491], degrees=22.01)
    goto_pose(lower, lower_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
