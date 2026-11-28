import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 22–163.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 22

    # Lift to the measured pose at frame 74.
    lift = grasp + [0.0418, -0.0177, 0.1335]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9157, -0.2295, -0.3299], degrees=57.99)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 80.
    carry = grasp + [0.0823, -0.0442, 0.1274]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.8897, -0.1291, -0.438], degrees=77.45)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 163.
    carry = grasp + [0.2145, 0.0074, 0.0523]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.7239, 0.2373, -0.6478], degrees=60.73)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 163
    withdraw = carry + [-0.1278, -0.0877, 0.0]
    goto_pose(withdraw, carry_wrist)


perform(selected_object)
