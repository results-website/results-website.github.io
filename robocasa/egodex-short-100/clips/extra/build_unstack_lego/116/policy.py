import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 68–135.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Lift to the measured pose at frame 135.
    lift = grasp + [-0.0151, 0.0469, 0.0356]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.2775, -0.958, -0.0726], degrees=10.2)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 135
    withdraw = lift + [0.0429, -0.074, 0.0007]
    goto_pose(withdraw, lift_wrist)


perform(selected_object)
