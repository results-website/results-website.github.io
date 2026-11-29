import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 49–78.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 49

    # Lift to the measured pose at frame 57.
    lift = grasp + [0.0369, -0.061, 0.0828]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.6687, -0.5451, -0.5057], degrees=18.53)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 65.
    carry = grasp + [0.0942, -0.1516, 0.0838]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.424, -0.2259, -0.877], degrees=32.62)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 78.
    lower = grasp + [0.1199, -0.1795, 0.003]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.2058, 0.108, -0.9726], degrees=37.51)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
