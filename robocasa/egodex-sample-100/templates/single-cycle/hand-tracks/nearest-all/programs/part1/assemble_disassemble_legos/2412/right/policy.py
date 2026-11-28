import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 194–220.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 194

    # Lift to the measured pose at frame 202.
    lift = grasp + [0.0314, -0.093, 0.0768]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7526, -0.3033, -0.5844], degrees=27.17)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 207.
    carry = grasp + [0.0443, -0.1421, 0.0803]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.5106, -0.3333, -0.7926], degrees=31.92)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 220.
    lower = grasp + [0.0302, -0.1805, -0.0639]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5283, 0.7012, -0.4788], degrees=41.81)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
