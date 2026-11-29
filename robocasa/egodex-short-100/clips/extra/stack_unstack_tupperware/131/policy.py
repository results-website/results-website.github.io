import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 30–91.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 30

    # Shift to the measured pose at frame 91.
    shift = grasp + [-0.0693, -0.4261, -0.1]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.6626, -0.0753, -0.7452], degrees=24.31)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 91
    withdraw = shift + [-0.0486, 0.0646, 0.1003]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
