import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 244–292.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 244

    # Translate to the measured pose at frame 292.
    translate = grasp + [-0.0159, -0.0142, -0.0193]
    translate_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6227, -0.764, -0.1689], degrees=9.06)
    goto_pose(translate, translate_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
