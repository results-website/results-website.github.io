import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 26–100.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 26

    # Lift to the measured pose at frame 41.
    lift = grasp + [-0.0393, 0.0485, 0.0915]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9742, -0.1111, 0.1966], degrees=36.72)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 46.
    carry = grasp + [-0.075, 0.0467, 0.0858]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.9577, 0.0131, 0.2876], degrees=46.62)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 100.
    lower = grasp + [-0.0698, 0.0536, 0.0433]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.7516, -0.3383, 0.5663], degrees=32.81)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 100
    withdraw = lower + [-0.0123, -0.0648, -0.0385]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
