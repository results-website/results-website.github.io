import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 34–82.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 34

    # Lower to the measured pose at frame 82.
    lower = grasp + [0.0359, 0.0015, -0.0933]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7279, 0.4627, -0.506], degrees=17.98)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 82
    withdraw = lower + [0.0198, -0.0542, 0.0102]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
