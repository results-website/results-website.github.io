import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 0–51.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Tilt to the measured pose at frame 34.
    tilt = grasp + [-0.0081, 0.1213, 0.1124]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9662, -0.0577, 0.2511], degrees=85.38)
    goto_pose(tilt, tilt_wrist)

    # Carry to the measured pose at frame 40.
    carry = grasp + [0.0381, 0.1559, 0.1144]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9644, -0.085, 0.2503], degrees=82.85)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 51.
    lower = grasp + [0.055, 0.1486, 0.0518]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9618, -0.0185, 0.2733], degrees=83.46)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 51
    withdraw = lower + [-0.0399, -0.0555, 0.0915]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
