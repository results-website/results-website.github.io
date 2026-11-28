import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 272–385.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 272

    # Tilt to the measured pose at frame 326.
    tilt = grasp + [0.0402, -0.159, -0.012]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.864, 0.0971, -0.4941], degrees=85.17)
    goto_pose(tilt, tilt_wrist)

    # Lift to the measured pose at frame 350.
    lift = grasp + [0.0378, -0.1801, 0.0234]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7201, 0.1876, -0.668], degrees=62.7)
    goto_pose(lift, lift_wrist)

    # Steady to the measured pose at frame 355.
    steady = grasp + [0.0387, -0.1951, 0.021]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[0.7856, 0.2622, -0.5604], degrees=64.57)
    goto_pose(steady, steady_wrist)

    # Carry to the measured pose at frame 385.
    carry = grasp + [0.0804, -0.1384, -0.0096]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.6621, -0.0923, -0.7437], degrees=62.19)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 385
    withdraw = carry + [-0.0544, -0.008, 0.0014]
    goto_pose(withdraw, carry_wrist)


perform(selected_object)
