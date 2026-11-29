import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 10–152.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 10

    # Lift to the measured pose at frame 59.
    lift = grasp + [0.0011, 0.031, 0.0577]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9585, 0.2806, 0.0504], degrees=63.5)
    goto_pose(lift, lift_wrist)

    # Return wrist to the measured pose at frame 152.
    return_wrist = grasp + [-0.0002, 0.0427, 0.0716]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[0.9073, -0.3757, 0.1891], degrees=37.34)
    goto_pose(return_wrist, return_wrist_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
