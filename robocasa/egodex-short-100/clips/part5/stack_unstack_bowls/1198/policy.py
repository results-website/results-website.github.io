import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 98–127.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 98

    # Carry to the measured pose at frame 116.
    carry = grasp + [0.0364, -0.1982, 0.0956]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5339, -0.1203, -0.8369], degrees=19.54)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 121.
    carry = grasp + [0.0052, -0.3248, 0.098]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2628, -0.1601, -0.9515], degrees=28.24)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 127.
    lower = grasp + [0.012, -0.3812, 0.0346]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.0179, 0.2195, -0.9754], degrees=26.33)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
