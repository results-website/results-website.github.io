import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 65–70.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 65

    # Lower to the measured pose at frame 70.
    lower = grasp + [-0.0463, -0.0073, -0.0348]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8627, 0.4068, 0.3004], degrees=11.19)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 70
    withdraw = lower + [-0.033, -0.0023, 0.0246]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
