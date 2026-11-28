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

    # Lift to the measured pose at frame 188.
    lift = grasp + [0.0188, -0.0406, 0.056]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7904, 0.572, -0.219], degrees=33.42)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 192.
    carry = grasp + [-0.0102, -0.0202, 0.0544]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.7558, 0.627, 0.1888], degrees=30.67)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 228.
    lower = grasp + [-0.0376, 0.0141, -0.0318]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7609, -0.3445, 0.5498], degrees=17.39)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 228
    withdraw = lower + [0.0147, 0.0024, -0.0099]
    goto_pose(withdraw, lower_wrist)


perform(selected_object, held_position, held_wrist)
