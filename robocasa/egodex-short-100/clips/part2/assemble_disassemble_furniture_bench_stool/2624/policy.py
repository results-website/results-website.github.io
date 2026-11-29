import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 25–75.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 25

    # Lift to the measured pose at frame 50.
    lift = grasp + [-0.034, -0.0358, 0.1542]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.6674, -0.7337, -0.1277], degrees=32.28)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 75.
    lower = grasp + [0.0037, -0.1372, -0.0477]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.0136, 0.1155, -0.9932], degrees=19.83)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 75
    withdraw = lower + [-0.0632, -0.0074, 0.1084]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
