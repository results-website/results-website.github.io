import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 167–197.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Carry to the measured pose at frame 173.
    carry = grasp + [-0.0651, -0.0447, 0.033]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.5062, -0.8278, 0.2421], degrees=25.03)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 176.
    carry = grasp + [-0.1073, -0.0894, 0.0342]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.7491, -0.599, 0.283], degrees=32.72)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 197.
    lower = grasp + [-0.1046, -0.1824, -0.0458]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.969, 0.23, -0.0906], degrees=33.65)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 197
    withdraw = lower + [0.0515, 0.0818, 0.037]
    goto_pose(withdraw, lower_wrist)


perform(selected_object, held_position, held_wrist)
