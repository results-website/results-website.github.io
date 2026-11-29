import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 15–20.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 15

    # Steady to the measured pose at frame 20.
    steady = grasp + [0.0063, -0.0017, -0.0062]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[0.9175, 0.2667, -0.2952], degrees=8.44)
    goto_pose(steady, steady_wrist)
    open_gripper()  # Estimated release at source frame 20


perform(selected_object)
