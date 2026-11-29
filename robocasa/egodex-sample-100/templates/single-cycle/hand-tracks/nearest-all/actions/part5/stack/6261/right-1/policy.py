import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 12–36.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 12

    # Translate to the measured pose at frame 36.
    translate = grasp + [0.1269, -0.0262, 0.0173]
    translate_wrist = turn_from_grasp(grasp_wrist, axis=[0.6255, -0.2624, -0.7348], degrees=21.95)
    goto_pose(translate, translate_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
