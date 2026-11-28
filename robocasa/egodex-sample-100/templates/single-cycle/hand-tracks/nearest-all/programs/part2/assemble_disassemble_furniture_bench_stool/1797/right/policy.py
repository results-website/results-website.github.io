import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–142.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Carry to the measured pose at frame 62.
    carry = grasp + [0.1698, 0.0599, 0.0149]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7792, -0.462, -0.4235], degrees=41.51)
    goto_pose(carry, carry_wrist)

    # Lift to the measured pose at frame 95.
    lift = grasp + [0.1361, 0.0254, 0.071]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7338, -0.5732, -0.3646], degrees=54.52)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 115.
    lower = grasp + [0.1373, -0.0483, -0.0207]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9951, -0.0372, -0.0917], degrees=66.16)
    goto_pose(lower, lower_wrist)

    # Lift to the measured pose at frame 125.
    lift = grasp + [0.0354, 0.0043, 0.0677]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.765, -0.6427, -0.0408], degrees=33.37)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 142.
    lower = grasp + [-0.0073, 0.0003, 0.0063]
    goto_pose(lower, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
