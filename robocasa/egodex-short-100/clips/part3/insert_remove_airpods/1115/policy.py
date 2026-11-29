import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 0–123.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Shift to the measured pose at frame 123.
    shift = grasp + [0.0246, 0.0392, 0.014]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4831, -0.0158, 0.8754], degrees=9.48)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
