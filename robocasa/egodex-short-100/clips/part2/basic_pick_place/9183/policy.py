import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 44–78.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Lift to the measured pose at frame 57.
    lift = grasp + [0.0409, -0.025, 0.0568]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.764, -0.5367, -0.3581], degrees=18.65)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 62.
    carry = grasp + [0.0745, -0.05, 0.0546]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.7058, -0.4217, -0.5693], degrees=25.94)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 78.
    lower = grasp + [0.0988, -0.0651, 0.0124]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.5128, -0.2871, -0.8091], degrees=25.12)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
