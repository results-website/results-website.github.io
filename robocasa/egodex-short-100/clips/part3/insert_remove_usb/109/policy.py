import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 25–86.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 25

    # Carry to the measured pose at frame 86.
    carry = grasp + [0.0848, -0.0267, 0.0225]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.7235, 0.6317, -0.2783], degrees=45.31)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 86
    withdraw = carry + [0.0234, 0.0145, 0.0496]
    goto_pose(withdraw, carry_wrist)


perform(selected_object)
