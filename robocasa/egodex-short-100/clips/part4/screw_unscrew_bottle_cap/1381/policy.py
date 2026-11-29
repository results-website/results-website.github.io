import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 44–68.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 44

    # Tilt to the measured pose at frame 68.
    tilt = grasp + [0.0021, 0.0168, 0.0003]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5657, -0.8138, 0.1336], degrees=18.86)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 68
    withdraw = tilt + [0.0167, 0.006, -0.0318]
    goto_pose(withdraw, tilt_wrist)


perform(selected_object)
