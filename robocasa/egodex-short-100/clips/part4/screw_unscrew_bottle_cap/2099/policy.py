import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 25–119.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 25

    # Shift to the measured pose at frame 67.
    shift = grasp + [-0.0485, -0.0509, -0.0347]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.4501, -0.8731, 0.1874], degrees=67.98)
    goto_pose(shift, shift_wrist)

    # Return wrist to the measured pose at frame 119.
    return_wrist = grasp + [-0.0268, -0.0324, -0.0248]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[0.6705, -0.6898, 0.2734], degrees=27.47)
    goto_pose(return_wrist, return_wrist_wrist)
    open_gripper()  # Estimated release at source frame 119
    withdraw = return_wrist + [-0.0043, 0.028, 0.0451]
    goto_pose(withdraw, return_wrist_wrist)


perform(selected_object)
