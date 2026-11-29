import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_toy_banana_1_1(selected_object):
    # Right hand, source frames 21–24.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 21

    # Steady to the measured pose at frame 24.
    steady = grasp + [0.0012, -0.0009, -0.0066]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 24
    withdraw = steady + [-0.0045, -0.0002, -0.0041]
    goto_pose(withdraw, grasp_wrist)
    return steady, grasp_wrist


def other_toy_banana_1_2(selected_object):
    # Right hand, source frames 30–39.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 30

    # Steady to the measured pose at frame 39.
    steady = grasp + [-0.0068, -0.0046, -0.0013]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 39
    withdraw = steady + [0.0005, 0.0023, -0.0038]
    goto_pose(withdraw, grasp_wrist)
    return steady, grasp_wrist


def other_toy_banana_1_3(selected_object):
    # Right hand, source frames 54–57.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 54

    # Steady to the measured pose at frame 57.
    steady = grasp + [-0.0014, 0.0018, 0.0143]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def use_tool_toy_banana_2_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 57–87.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 66.
    lift = grasp + [0.0046, 0.0008, 0.0842]
    goto_pose(lift, grasp_wrist)

    # Carry to the measured pose at frame 74.
    carry = grasp + [0.0411, -0.0337, 0.0836]
    goto_pose(carry, grasp_wrist)

    # Carry to the measured pose at frame 87.
    carry = grasp + [0.1032, -0.1291, 0.0468]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.014, 0.0853, -0.9963], degrees=24.97)
    goto_pose(carry, carry_wrist)
    # The observed interval ends with the object still near the hand.
    return carry, carry_wrist


def perform():
    object_toy_banana_1 = 'proposed-1'

    # Phase 2 · right hand picks up toy banana and turns it over
    held_position, held_wrist = other_toy_banana_1_1(object_toy_banana_1)
    held_position, held_wrist = other_toy_banana_1_2(object_toy_banana_1)
    held_position, held_wrist = other_toy_banana_1_3(object_toy_banana_1)

    # Phase 3 · right hand uses toy banana to scoop something into the bowl
    held_position, held_wrist = use_tool_toy_banana_2_1(object_toy_banana_1, held_position, held_wrist)


perform()
