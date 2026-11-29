import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 42–140.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Turn to the measured pose at frame 140.
    turn = grasp + [0.0099, -0.0013, 0.0037]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[0.3918, -0.5318, 0.7508], degrees=13.43)
    goto_pose(turn, turn_wrist)
    open_gripper()  # Estimated release at source frame 140
    withdraw = turn + [0.0, 0.0, -0.0004]
    goto_pose(withdraw, turn_wrist)


perform(selected_object)
