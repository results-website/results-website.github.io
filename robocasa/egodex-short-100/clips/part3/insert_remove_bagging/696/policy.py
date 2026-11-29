import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 137–149.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 137

    # Tilt to the measured pose at frame 149.
    tilt = grasp + [0.1521, 0.0882, -0.2643]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4779, 0.8572, -0.192], degrees=90.53)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 149
    withdraw = tilt + [-0.094, -0.0571, 0.0206]
    goto_pose(withdraw, tilt_wrist)


perform(selected_object)
