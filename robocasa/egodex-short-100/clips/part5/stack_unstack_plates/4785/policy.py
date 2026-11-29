import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 64–74.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 64

    # Turn to the measured pose at frame 74.
    turn = grasp + [-0.0129, 0.03, -0.0038]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2824, -0.218, 0.9342], degrees=18.3)
    goto_pose(turn, turn_wrist)
    open_gripper()  # Estimated release at source frame 74
    withdraw = turn + [-0.0465, 0.0724, 0.0258]
    goto_pose(withdraw, turn_wrist)


perform(selected_object)
