import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_remote_control_1_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–10.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Turn to the measured pose at frame 10.
    turn = grasp + [0.014, 0.012, -0.0025]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[-0.6729, 0.7188, -0.1744], degrees=14.16)
    goto_pose(turn, turn_wrist)
    # The observed interval ends with the object still near the hand.
    return turn, turn_wrist


def operate_fixture_remote_control_2_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 10–35.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 35.
    tilt = grasp + [0.013, 0.0095, -0.0091]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9862, 0.0503, -0.1578], degrees=47.32)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def operate_fixture_remote_control_3_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 35–56.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 56.
    steady = grasp + [-0.0136, 0.0005, -0.0014]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def operate_fixture_remote_control_4_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 56–76.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 76.
    steady = grasp + [-0.0079, 0.0057, 0.0006]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def operate_fixture_remote_control_5_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 76–96.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 96.
    shift = grasp + [0.0009, -0.0185, 0.0077]
    goto_pose(shift, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, grasp_wrist


def operate_fixture_remote_control_6_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 96–117.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 117.
    steady = grasp + [0.0043, 0.0041, 0.0011]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def carry_remote_control_7_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 117–137.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 137.
    tilt = grasp + [-0.0041, -0.0031, 0.0107]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.8828, 0.0463, 0.4675], degrees=54.48)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def operate_fixture_remote_control_8_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 137–157.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 157.
    shift = grasp + [0.0262, 0.0272, -0.0115]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.947, -0.2157, -0.238], degrees=8.07)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def operate_fixture_remote_control_9_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 157–182.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 182.
    steady = grasp + [0.0101, -0.0062, 0.0133]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def operate_fixture_remote_control_10_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 182–203.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Carry to the measured pose at frame 203.
    carry = grasp + [-0.0822, -0.0832, 0.0262]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8524, 0.2263, -0.4714], degrees=46.27)
    goto_pose(carry, carry_wrist)
    # The observed interval ends with the object still near the hand.
    return carry, carry_wrist


def operate_fixture_remote_control_11_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 203–223.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 223.
    lift = grasp + [0.0075, 0.0089, 0.0416]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9063, 0.3825, -0.1798], degrees=44.5)
    goto_pose(lift, lift_wrist)
    # The observed interval ends with the object still near the hand.
    return lift, lift_wrist


def operate_fixture_remote_control_12_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 223–243.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 243.
    tilt = grasp + [0.0057, -0.001, -0.0045]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.6902, -0.7055, 0.161], degrees=19.01)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def operate_fixture_remote_control_13_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 243–264.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 264.
    shift = grasp + [0.0224, 0.0257, 0.0025]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.4084, 0.0198, 0.9126], degrees=17.65)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def carry_remote_control_14_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 264–284.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 284.
    steady = grasp + [-0.0092, -0.0075, -0.0015]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def perform(held_position, held_wrist):
    object_remote_control_1 = 'nearest'

    # Phase 1 · Hand picks up the remote control from the table.
    held_position, held_wrist = carry_remote_control_1_1(object_remote_control_1, held_position, held_wrist)

    # Phase 2 · Hand presses buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_2_1(object_remote_control_1, held_position, held_wrist)

    # Phase 3 · Hand continues pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_3_1(object_remote_control_1, held_position, held_wrist)

    # Phase 4 · Hand keeps pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_4_1(object_remote_control_1, held_position, held_wrist)

    # Phase 5 · Hand continues pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_5_1(object_remote_control_1, held_position, held_wrist)

    # Phase 6 · Hand keeps pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_6_1(object_remote_control_1, held_position, held_wrist)

    # Phase 7 · Hand puts down the remote control on the table.
    held_position, held_wrist = carry_remote_control_7_1(object_remote_control_1, held_position, held_wrist)

    # Phase 8 · Hand picks up the remote control again and presses buttons.
    held_position, held_wrist = operate_fixture_remote_control_8_1(object_remote_control_1, held_position, held_wrist)

    # Phase 9 · Hand continues pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_9_1(object_remote_control_1, held_position, held_wrist)

    # Phase 10 · Hand keeps pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_10_1(object_remote_control_1, held_position, held_wrist)

    # Phase 11 · Hand continues pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_11_1(object_remote_control_1, held_position, held_wrist)

    # Phase 12 · Hand keeps pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_12_1(object_remote_control_1, held_position, held_wrist)

    # Phase 13 · Hand continues pressing buttons on the remote control.
    held_position, held_wrist = operate_fixture_remote_control_13_1(object_remote_control_1, held_position, held_wrist)

    # Phase 14 · Hand puts down the remote control on the table.
    held_position, held_wrist = carry_remote_control_14_1(object_remote_control_1, held_position, held_wrist)


perform(held_position, held_wrist)
