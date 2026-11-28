import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 34–113.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 34

    # Lift to the measured pose at frame 74.
    lift = grasp + [-0.0364, -0.0139, 0.0286]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8013, 0.5782, -0.1537], degrees=51.66)
    goto_pose(lift, lift_wrist)

    # Lift to the measured pose at frame 113.
    lift = grasp + [-0.0616, 0.0115, 0.0641]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9715, -0.1877, -0.1448], degrees=23.34)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 113
    withdraw = lift + [-0.0559, 0.0378, -0.0826]
    goto_pose(withdraw, lift_wrist)


perform(selected_object)
