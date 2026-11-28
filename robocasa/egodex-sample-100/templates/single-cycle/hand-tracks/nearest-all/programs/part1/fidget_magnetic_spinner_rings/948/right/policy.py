import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 25–472.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 25

    # Lift to the measured pose at frame 64.
    lift = grasp + [0.0312, -0.052, 0.0868]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7296, -0.6196, -0.2894], degrees=25.47)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 356.
    carry = grasp + [0.0443, -0.1035, 0.0617]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.4365, -0.4058, -0.803], degrees=19.54)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 472.
    lower = grasp + [0.029, -0.0328, -0.0131]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.8125, 0.4978, -0.3033], degrees=41.38)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 472
    withdraw = lower + [-0.0557, -0.042, 0.0292]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
