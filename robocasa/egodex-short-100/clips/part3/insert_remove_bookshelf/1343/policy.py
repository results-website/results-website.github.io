import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 23–52.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 23

    # Shift to the measured pose at frame 52.
    shift = grasp + [-0.1159, -0.0706, -0.003]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8051, -0.561, -0.1925], degrees=39.11)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 52
    withdraw = shift + [-0.1319, 0.043, 0.0133]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
