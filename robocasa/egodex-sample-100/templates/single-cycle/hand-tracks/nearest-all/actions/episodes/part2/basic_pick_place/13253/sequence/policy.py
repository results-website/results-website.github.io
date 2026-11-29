import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_screwdriver_1_1(selected_object):
    # Right hand, source frames 24–24.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def put_down_screwdriver_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 24–33.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 33.
    lower = grasp + [0.0164, -0.006, -0.0208]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7026, 0.6379, 0.3155], degrees=8.81)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 33
    withdraw = lower + [0.0133, 0.2581, 0.1256]
    goto_pose(withdraw, lower_wrist)
    return lower, lower_wrist


def perform():
    object_screwdriver_1 = 'nearest'

    # Phase 2 · right hand carries the screwdriver to the container
    held_position, held_wrist = carry_screwdriver_1_1(object_screwdriver_1)

    # Phase 3 · right hand puts the screwdriver into the container
    held_position, held_wrist = put_down_screwdriver_2_1(object_screwdriver_1, held_position, held_wrist)


perform()
