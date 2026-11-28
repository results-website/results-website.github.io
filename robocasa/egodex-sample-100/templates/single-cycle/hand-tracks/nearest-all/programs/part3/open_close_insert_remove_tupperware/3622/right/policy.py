import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 123–144.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 123

    # Lift to the measured pose at frame 129.
    lift = grasp + [0.0202, -0.0438, 0.0669]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8509, -0.3847, -0.3578], degrees=23.42)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 132.
    carry = grasp + [0.0343, -0.0843, 0.0658]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.598, -0.4644, -0.6532], degrees=25.73)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 144.
    lower = grasp + [0.0508, -0.116, -0.0077]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.354, -0.0178, -0.9351], degrees=18.53)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 144
    withdraw = lower + [0.0052, 0.0873, 0.0016]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
