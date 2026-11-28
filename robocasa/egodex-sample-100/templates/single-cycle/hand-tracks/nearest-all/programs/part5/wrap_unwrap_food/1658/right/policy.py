import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 187–253.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 187

    # Lift to the measured pose at frame 233.
    lift = grasp + [0.0628, 0.0259, 0.0964]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.969, -0.2469, -0.0063], degrees=33.58)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 237.
    carry = grasp + [0.1294, -0.0222, 0.1007]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.8018, -0.3596, -0.4772], degrees=31.45)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 253.
    lower = grasp + [0.2004, -0.067, -0.0166]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.1332, -0.2511, -0.9587], degrees=26.2)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 253
    withdraw = lower + [-0.1277, -0.0099, 0.089]
    goto_pose(withdraw, lower_wrist)


perform(selected_object)
