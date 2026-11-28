import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–228.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 90.
    tilt = grasp + [-0.0228, 0.0156, 0.0107]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.6409, 0.608, 0.4686], degrees=85.28)
    goto_pose(tilt, tilt_wrist)

    # Carry to the measured pose at frame 119.
    carry = grasp + [-0.0491, 0.041, -0.008]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.3266, 0.6921, 0.6437], degrees=50.01)
    goto_pose(carry, carry_wrist)

    # Lift to the measured pose at frame 144.
    lift = grasp + [-0.0219, 0.0045, 0.0304]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.799, 0.4526, 0.396], degrees=56.59)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 228.
    lower = grasp + [-0.0176, 0.0127, 0.0039]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.706, 0.6024, 0.3724], degrees=49.95)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 228
    withdraw = lower + [-0.0049, -0.0071, 0.0263]
    goto_pose(withdraw, lower_wrist)


perform(selected_object, held_position, held_wrist)
