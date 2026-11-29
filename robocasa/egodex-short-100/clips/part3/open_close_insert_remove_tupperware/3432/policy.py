import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 15–50.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 15

    # Shift to the measured pose at frame 36.
    shift = grasp + [0.0173, -0.0421, 0.0284]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7725, -0.3356, -0.5391], degrees=29.64)
    goto_pose(shift, shift_wrist)

    # Lower to the measured pose at frame 50.
    lower = grasp + [0.0285, -0.0599, -0.0133]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3765, -0.6944, -0.6132], degrees=42.81)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 50
    withdraw = lower + [-0.0215, 0.0376, 0.0216]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
