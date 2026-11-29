import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 9–52.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 9

    # Lift to the measured pose at frame 19.
    lift = grasp + [0.011, 0.032, 0.107]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.4043, -0.913, 0.0548], degrees=37.39)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 44.
    carry = grasp + [0.0012, 0.0721, 0.1017]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0441, -0.8367, 0.546], degrees=34.71)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 52.
    lower = grasp + [-0.0205, 0.0853, 0.0678]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.1472, -0.4936, 0.8572], degrees=31.32)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
