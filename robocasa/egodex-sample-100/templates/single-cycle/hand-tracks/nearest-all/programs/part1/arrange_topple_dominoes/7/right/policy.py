import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 33–62.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 33

    # Shift to the measured pose at frame 62.
    shift = grasp + [-0.005, 0.1264, -0.0002]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.482, -0.0977, 0.8707], degrees=18.42)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 62
    withdraw = shift + [-0.0809, -0.0196, 0.0337]
    goto_pose(withdraw, shift_wrist)


perform(selected_object)
