import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 18–37.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Translate to the measured pose at frame 37.
    translate = grasp + [0.1137, -0.1589, 0.1342]
    translate_wrist = turn_from_grasp(grasp_wrist, axis=[-0.19, -0.1498, -0.9703], degrees=36.59)
    goto_pose(translate, translate_wrist)
    open_gripper()  # Estimated release at source frame 37


perform(selected_object, held_position, held_wrist)
