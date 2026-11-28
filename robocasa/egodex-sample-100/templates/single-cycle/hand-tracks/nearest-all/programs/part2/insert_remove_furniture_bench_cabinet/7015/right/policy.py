import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 30–43.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 43.
    tilt = grasp + [-0.0022, -0.0001, -0.0097]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.5832, 0.6868, 0.4339], degrees=18.62)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 43
    withdraw = tilt + [-0.0537, 0.0475, -0.0155]
    goto_pose(withdraw, tilt_wrist)


perform(selected_object, held_position, held_wrist)
