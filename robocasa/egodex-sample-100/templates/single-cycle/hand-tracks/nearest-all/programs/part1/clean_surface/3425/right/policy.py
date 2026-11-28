import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 142–172.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 142

    # Lift to the measured pose at frame 158.
    lift = grasp + [-0.0017, 0.005, 0.0557]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.298, -0.9544, -0.0168], degrees=19.06)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 161.
    carry = grasp + [-0.0157, 0.1411, 0.0494]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.6199, -0.356, 0.6993], degrees=33.62)
    goto_pose(carry, carry_wrist)

    # Carry to the measured pose at frame 172.
    carry = grasp + [-0.1265, 0.3331, 0.005]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.3948, 0.1041, 0.9128], degrees=67.07)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 172
    withdraw = carry + [0.07, -0.0823, 0.0088]
    goto_pose(withdraw, carry_wrist)


perform(selected_object)
