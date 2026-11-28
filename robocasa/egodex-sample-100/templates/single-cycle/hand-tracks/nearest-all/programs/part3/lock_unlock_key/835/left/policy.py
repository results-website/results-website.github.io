import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–159.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Carry to the measured pose at frame 39.
    carry = grasp + [-0.0713, -0.0222, -0.0134]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.4651, 0.2265, -0.8558], degrees=23.14)
    goto_pose(carry, carry_wrist)

    # Lift to the measured pose at frame 107.
    lift = grasp + [-0.0508, -0.0419, 0.0494]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5172, -0.855, -0.0374], degrees=46.77)
    goto_pose(lift, lift_wrist)

    # Steady to the measured pose at frame 112.
    steady = grasp + [-0.0519, -0.0422, 0.0536]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5036, -0.8633, -0.0337], degrees=50.16)
    goto_pose(steady, steady_wrist)

    # Lower to the measured pose at frame 159.
    lower = grasp + [-0.0187, -0.033, 0.0103]
    goto_pose(lower, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
