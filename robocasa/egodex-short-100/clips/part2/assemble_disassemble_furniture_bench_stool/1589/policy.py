import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 24–64.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 24

    # Lift to the measured pose at frame 40.
    lift = grasp + [-0.0176, 0.0678, 0.1314]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.2547, -0.9298, 0.2656], degrees=24.85)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 47.
    carry = grasp + [-0.0041, 0.1426, 0.1283]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.3046, -0.743, 0.5959], degrees=26.98)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 64.
    lower = grasp + [0.0226, 0.1735, 0.0405]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.1199, -0.1335, 0.9838], degrees=19.85)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 64
    withdraw = lower + [-0.0686, -0.0573, 0.0301]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
