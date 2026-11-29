import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 40–75.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 40

    # Lift to the measured pose at frame 56.
    lift = grasp + [0.0442, 0.0406, 0.1527]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9413, -0.3158, 0.1192], degrees=15.01)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 64.
    carry = grasp + [0.1086, 0.0459, 0.1486]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.9279, -0.2908, -0.2331], degrees=13.17)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 75.
    lower = grasp + [0.1569, 0.0183, 0.0738]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.2438, -0.026, -0.9695], degrees=16.94)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 75
    withdraw = lower + [-0.0382, 0.0062, 0.0614]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
