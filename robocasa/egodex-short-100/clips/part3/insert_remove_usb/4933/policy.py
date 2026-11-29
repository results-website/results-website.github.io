import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 25–93.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 25

    # Steady to the measured pose at frame 93.
    steady = grasp + [0.0094, 0.0048, 0.0062]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9289, 0.2021, 0.3103], degrees=9.7)
    goto_pose(steady, steady_wrist)
    open_gripper()  # Estimated release at source frame 93
    withdraw = steady + [-0.0519, 0.0229, 0.0658]
    goto_pose(withdraw, steady_wrist)


perform(selected_object)
