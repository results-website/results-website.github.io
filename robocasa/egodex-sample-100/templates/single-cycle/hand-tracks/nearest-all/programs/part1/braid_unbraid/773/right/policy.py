import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 156–217.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 175.
    shift = grasp + [-0.1659, 0.0353, 0.0093]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.1225, -0.0569, 0.9908], degrees=27.6)
    goto_pose(shift, shift_wrist)

    # Shift to the measured pose at frame 217.
    shift = grasp + [-0.0585, -0.0279, 0.0025]
    goto_pose(shift, grasp_wrist)
    open_gripper()  # Estimated release at source frame 217
    withdraw = shift + [-0.0517, -0.0099, 0.0024]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object, held_position, held_wrist)
