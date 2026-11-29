import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 25–91.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 25

    # Lift to the measured pose at frame 81.
    lift = grasp + [0.0533, 0.0171, 0.1095]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.3082, -0.8341, -0.4575], degrees=19.15)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 86.
    carry = grasp + [0.0758, 0.0663, 0.1135]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0926, -0.964, -0.2493], degrees=20.09)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 91.
    lower = grasp + [0.1034, 0.0948, 0.054]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2433, -0.8805, -0.4069], degrees=12.29)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
