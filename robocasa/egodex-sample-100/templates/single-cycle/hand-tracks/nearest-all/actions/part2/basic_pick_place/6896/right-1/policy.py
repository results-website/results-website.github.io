import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 46–79.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 64.
    translate = grasp + [0.0425, -0.0865, 0.066]
    translate_wrist = turn_from_grasp(grasp_wrist, axis=[0.7305, -0.3926, -0.5587], degrees=15.54)
    goto_pose(translate, translate_wrist)
    open_gripper()  # Estimated release at source frame 79


perform(selected_object, held_position, held_wrist)
