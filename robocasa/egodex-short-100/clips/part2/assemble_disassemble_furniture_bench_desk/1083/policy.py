import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 0–139.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Shift to the measured pose at frame 89.
    shift = grasp + [-0.033, -0.0266, -0.0217]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.1403, 0.5704, -0.8093], degrees=35.99)
    goto_pose(shift, shift_wrist)

    # Shift to the measured pose at frame 139.
    shift = grasp + [0.0233, 0.0198, -0.0096]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0855, 0.4007, 0.9122], degrees=15.33)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 139
    withdraw = shift + [0.0409, 0.0234, -0.0558]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
