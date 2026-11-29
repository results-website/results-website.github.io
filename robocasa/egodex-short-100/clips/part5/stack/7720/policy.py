import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 40–61.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 40

    # Lift to the measured pose at frame 46.
    lift = grasp + [0.0298, -0.0253, 0.0816]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.6225, -0.5119, -0.592], degrees=11.12)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 51.
    carry = grasp + [0.0745, -0.0659, 0.0763]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.0895, -0.4301, -0.8983], degrees=17.53)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 61.
    lower = grasp + [0.1087, -0.0942, 0.0112]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0446, -0.1115, -0.9928], degrees=22.87)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 61
    withdraw = lower + [-0.0444, 0.0101, 0.1014]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
