import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 23–69.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 23

    # Carry to the measured pose at frame 38.
    carry = grasp + [-0.2032, -0.0186, -0.0523]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[0.3173, -0.4661, -0.8259], degrees=59.89)
    goto_pose(carry, carry_wrist)

    # Lift to the measured pose at frame 69.
    lift = grasp + [-0.0863, 0.0977, 0.1781]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.146, -0.9731, -0.178], degrees=46.23)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
