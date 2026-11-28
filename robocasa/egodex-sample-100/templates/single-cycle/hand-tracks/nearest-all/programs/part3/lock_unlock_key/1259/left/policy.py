import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 15–108.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 15

    # Lift to the measured pose at frame 39.
    lift = grasp + [-0.0554, -0.0067, 0.0538]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0423, -0.6753, -0.7364], degrees=26.51)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 95.
    lower = grasp + [-0.0755, -0.0218, 0.0249]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1147, 0.4336, -0.8938], degrees=25.19)
    goto_pose(lower, lower_wrist)

    # Carry to the measured pose at frame 108.
    carry = grasp + [-0.0406, -0.001, 0.0004]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.749, -0.6213, -0.2304], degrees=34.46)
    goto_pose(carry, carry_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
