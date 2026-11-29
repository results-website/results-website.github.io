import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_remote_control_1_1(selected_object):
    # Left hand, source frames 132–137.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 132

    # Tilt to the measured pose at frame 137.
    tilt = grasp + [-0.01, 0.0012, -0.0289]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.8796, 0.4746, 0.0311], degrees=18.96)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def operate_fixture_remote_control_2_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 137–157.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 157.
    shift = grasp + [0.052, 0.0144, 0.0105]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8855, 0.3825, 0.2639], degrees=40.24)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def carry_remote_control_3_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 157–182.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 182.
    shift = grasp + [-0.0022, 0.0398, 0.0075]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.731, 0.6817, -0.0318], degrees=9.12)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def operate_fixture_remote_control_4_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 182–203.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 203.
    steady = grasp + [-0.0011, 0.0025, 0.0053]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def carry_remote_control_5_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 203–223.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 223.
    steady = grasp + [-0.0008, -0.0083, 0.0137]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def operate_fixture_remote_control_6_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 223–243.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 243.
    steady = grasp + [0.0086, 0.004, 0.0156]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def carry_remote_control_7_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 243–264.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Turn to the measured pose at frame 264.
    turn = grasp + [-0.003, -0.0009, 0.0052]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[0.7905, 0.1348, 0.5974], degrees=16.62)
    goto_pose(turn, turn_wrist)
    # The observed interval ends with the object still near the hand.
    return turn, turn_wrist


def operate_fixture_remote_control_8_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 264–284.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 284.
    tilt = grasp + [0.0132, 0.0143, -0.0063]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2387, 0.7669, -0.5957], degrees=26.05)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def carry_remote_control_9_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 284–289.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 289.
    tilt = grasp + [0.0007, 0.0004, 0.0024]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.803, -0.5411, 0.2498], degrees=31.31)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 289
    withdraw = tilt + [0.0326, 0.0508, -0.012]
    goto_pose(withdraw, tilt_wrist)
    return tilt, tilt_wrist


def perform():
    object_remote_control_1 = 'nearest'

    # Phase 7 · Hand puts down the remote control.
    held_position, held_wrist = carry_remote_control_1_1(object_remote_control_1)

    # Phase 8 · Hand presses buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_2_1(object_remote_control_1, held_position, held_wrist)

    # Phase 9 · Hand puts down the remote control.
    held_position, held_wrist = carry_remote_control_3_1(object_remote_control_1, held_position, held_wrist)

    # Phase 10 · Hand presses buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_4_1(object_remote_control_1, held_position, held_wrist)

    # Phase 11 · Hand puts down the remote control.
    held_position, held_wrist = carry_remote_control_5_1(object_remote_control_1, held_position, held_wrist)

    # Phase 12 · Hand presses buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_6_1(object_remote_control_1, held_position, held_wrist)

    # Phase 13 · Hand puts down the remote control.
    held_position, held_wrist = carry_remote_control_7_1(object_remote_control_1, held_position, held_wrist)

    # Phase 14 · Hand presses buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_8_1(object_remote_control_1, held_position, held_wrist)

    # Phase 15 · Hand puts down the remote control.
    held_position, held_wrist = carry_remote_control_9_1(object_remote_control_1, held_position, held_wrist)


perform()
