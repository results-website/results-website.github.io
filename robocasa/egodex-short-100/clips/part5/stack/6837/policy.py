import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 0–75.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Lift to the measured pose at frame 13.
    lift = grasp + [0.0185, 0.0487, 0.121]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9074, -0.2626, 0.3281], degrees=21.21)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 19.
    carry = grasp + [0.0279, 0.1668, 0.1166]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8144, 0.098, 0.572], degrees=55.81)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 33.
    lower = grasp + [0.0123, 0.2687, -0.0596]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8121, 0.2473, 0.5285], degrees=97.72)
    goto_pose(lower, lower_wrist)

    # Steady to the measured pose at frame 36.
    steady = grasp + [0.014, 0.2711, -0.0724]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8157, 0.2419, 0.5255], degrees=97.53)
    goto_pose(steady, steady_wrist)

    # Return wrist to the measured pose at frame 75.
    return_wrist = grasp + [0.0143, 0.0414, 0.0651]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1, -0.0473, 0.9939], degrees=15.0)
    goto_pose(return_wrist, return_wrist_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
