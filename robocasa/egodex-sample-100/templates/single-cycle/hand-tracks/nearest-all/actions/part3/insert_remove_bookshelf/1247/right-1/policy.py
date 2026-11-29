import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 22–141.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 22

    # Lift to the measured pose at frame 81.
    lift = grasp + [0.0911, -0.044, 0.1188]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8858, -0.1275, -0.4463], degrees=77.87)
    goto_pose(lift, lift_wrist)

    # Translate to the measured pose at frame 141.
    translate = grasp + [0.214, 0.0195, 0.0562]
    translate_wrist = turn_from_grasp(grasp_wrist, axis=[0.7872, 0.2205, -0.5759], degrees=66.31)
    goto_pose(translate, translate_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object)
