import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 45–62.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 45

    # Shift to the measured pose at frame 62.
    shift = grasp + [-0.0114, 0.0691, -0.0262]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9637, -0.2317, 0.1325], degrees=40.83)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 62
    withdraw = shift + [-0.0044, 0.0077, -0.0059]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
