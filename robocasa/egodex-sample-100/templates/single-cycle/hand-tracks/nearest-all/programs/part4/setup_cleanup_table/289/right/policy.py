import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 168–212.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 168

    # Carry to the measured pose at frame 188.
    carry = grasp + [-0.0402, 0.2151, 0.1074]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.8275, 0.5431, -0.1427], degrees=66.64)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 194.
    carry = grasp + [-0.0708, 0.392, 0.1035]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.8397, 0.54, -0.0572], degrees=83.96)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 212.
    carry = grasp + [-0.1125, 0.5432, 0.03]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.818, 0.5634, -0.1159], degrees=79.38)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 212
    withdraw = carry + [0.0394, -0.072, 0.0311]
    goto_pose(withdraw, carry_wrist)


perform(selected_object)
