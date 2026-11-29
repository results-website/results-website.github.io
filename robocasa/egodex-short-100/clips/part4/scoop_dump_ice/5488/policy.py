import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 23–161.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 23

    # Carry to the measured pose at frame 126.
    carry = grasp + [0.0094, 0.0698, 0.0407]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5618, -0.2042, 0.8017], degrees=27.47)
    goto_pose(carry, carry_wrist)

    # Turn to the measured pose at frame 161.
    turn = grasp + [0.0534, -0.1155, -0.1658]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[0.5524, 0.0028, -0.8336], degrees=43.28)
    goto_pose(turn, turn_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
