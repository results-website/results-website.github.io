import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 167–203.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 203.
    lift = grasp + [-0.0207, -0.0122, 0.0258]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.2542, -0.9536, -0.1616], degrees=22.15)
    goto_pose(lift, lift_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
