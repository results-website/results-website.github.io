import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 29–53.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 29

    # Lift to the measured pose at frame 53.
    lift = grasp + [0.1277, -0.067, 0.1235]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.177, -0.2137, -0.9607], degrees=28.03)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 53
    withdraw = lift + [0.0158, -0.011, -0.0184]
    goto_pose(withdraw, lift_wrist)


perform(selected_object)
