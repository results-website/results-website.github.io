import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_rubber_duck_1_1(selected_object):
    # Right hand, source frames 123–130.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 123

    # Lift to the measured pose at frame 130.
    lift = grasp + [0.0231, -0.0534, 0.0743]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.7939, -0.4138, -0.4456], degrees=25.79)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.
    return lift, lift_wrist


def other_rubber_duck_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 130–144.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 144.
    lower = grasp + [0.0244, -0.0519, -0.0839]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8536, 0.4747, -0.2144], degrees=29.43)
    goto_pose(lower, lower_wrist)
    open_gripper()  # Estimated release at source frame 144
    withdraw = lower + [0.0052, 0.0873, 0.0016]
    goto_pose(withdraw, lower_wrist)
    return lower, lower_wrist


def perform():
    object_rubber_duck_1 = 'nearest'

    # Phase 3 · removes yellow rubber duck from container
    held_position, held_wrist = other_rubber_duck_1_1(object_rubber_duck_1)

    # Phase 4 · moves yellow rubber duck on table
    held_position, held_wrist = other_rubber_duck_2_1(object_rubber_duck_1, held_position, held_wrist)


perform()
