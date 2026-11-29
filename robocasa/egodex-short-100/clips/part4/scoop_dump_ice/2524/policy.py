import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 14–58.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 14

    # Carry to the measured pose at frame 42.
    carry = grasp + [-0.011, 0.067, 0.0175]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9767, -0.2086, -0.0496], degrees=64.65)
    goto_pose(carry, carry_wrist)

    # Lift to the measured pose at frame 49.
    lift = grasp + [-0.0027, 0.032, 0.0425]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8783, -0.4188, -0.2307], degrees=36.63)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 58.
    lower = grasp + [0.0085, -0.0028, -0.0026]
    goto_pose(lower, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
