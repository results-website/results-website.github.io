import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 39–138.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 39

    # Lift to the measured pose at frame 112.
    lift = grasp + [0.0094, 0.0271, 0.0391]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4346, 0.6822, 0.5879], degrees=24.07)
    goto_pose(lift, lift_wrist)

    # Tilt to the measured pose at frame 138.
    tilt = grasp + [-0.0217, 0.0963, -0.127]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.9321, -0.1061, 0.3464], degrees=68.64)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 138
    withdraw = tilt + [-0.0159, -0.0451, -0.0338]
    goto_pose(withdraw, tilt_wrist)


perform(selected_object)
