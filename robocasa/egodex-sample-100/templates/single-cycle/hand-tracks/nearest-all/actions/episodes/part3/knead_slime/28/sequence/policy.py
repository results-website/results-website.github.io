import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def other_tissue_1_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–10.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 10.
    shift = grasp + [-0.0165, 0.0058, -0.0147]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.6253, 0.4142, -0.6614], degrees=15.21)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_tissue_2_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 10–20.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Turn to the measured pose at frame 20.
    turn = grasp + [-0.0042, -0.006, -0.0064]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[0.7217, -0.6607, -0.2063], degrees=15.56)
    goto_pose(turn, turn_wrist)
    # The observed interval ends with the object still near the hand.
    return turn, turn_wrist


def other_tissue_3_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 20–35.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 35.
    shift = grasp + [0.0339, -0.0054, 0.0002]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0468, 0.2107, 0.9764], degrees=11.53)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_tissue_4_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 35–46.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 46.
    tilt = grasp + [0.0032, 0.0128, 0.0209]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9726, 0.2241, 0.0617], degrees=28.83)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def other_tissue_5_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 46–61.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 61.
    tilt = grasp + [-0.0031, -0.0166, -0.0278]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.9725, -0.2327, -0.0125], degrees=31.16)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def other_tissue_6_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 61–71.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 71.
    steady = grasp + [0.0009, 0.0038, 0.0098]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_tissue_7_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 71–86.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 86.
    tilt = grasp + [-0.0021, -0.0004, 0.0032]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9126, 0.3849, -0.138], degrees=40.14)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def other_tissue_8_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 86–96.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 96.
    tilt = grasp + [-0.0001, -0.0152, 0.0005]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.9361, -0.3516, 0.0075], degrees=22.58)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def other_tissue_9_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 96–106.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 106.
    tilt = grasp + [0.0116, -0.013, -0.0101]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.8722, -0.4847, 0.066], degrees=21.52)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def other_tissue_10_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 106–122.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 122.
    tilt = grasp + [0.0006, 0.0057, 0.0151]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9425, 0.3274, -0.0673], degrees=29.57)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def other_tissue_11_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 122–132.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Turn to the measured pose at frame 132.
    turn = grasp + [0.0016, 0.0078, -0.0023]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7358, 0.6202, -0.2721], degrees=17.12)
    goto_pose(turn, turn_wrist)
    # The observed interval ends with the object still near the hand.
    return turn, turn_wrist


def other_tissue_12_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 132–142.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 142.
    steady = grasp + [-0.0045, -0.0097, 0.0142]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_tissue_13_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 142–157.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Turn to the measured pose at frame 157.
    turn = grasp + [0.0004, 0.0147, -0.0086]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[0.6052, -0.7326, 0.3114], degrees=14.84)
    goto_pose(turn, turn_wrist)
    # The observed interval ends with the object still near the hand.
    return turn, turn_wrist


def other_tissue_14_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 157–167.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 167.
    shift = grasp + [0.0106, 0.0108, 0.0179]
    goto_pose(shift, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, grasp_wrist


def other_tissue_15_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 167–182.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 182.
    lower = grasp + [-0.0276, -0.0291, -0.0283]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[0.9431, 0.0906, -0.3198], degrees=61.25)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.
    return lower, lower_wrist


def other_tissue_16_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 182–193.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 193.
    steady = grasp + [-0.0024, 0.001, -0.013]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[0.992, -0.0421, 0.1192], degrees=9.73)
    goto_pose(steady, steady_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, steady_wrist


def other_tissue_17_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 193–203.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 203.
    steady = grasp + [-0.0152, 0.0028, 0.0076]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_tissue_18_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 203–218.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 218.
    steady = grasp + [-0.0182, 0.008, 0.0024]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_tissue_19_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 218–228.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 228.
    steady = grasp + [-0.0166, 0.0036, 0.0013]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_tissue_20_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 228–238.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 238.
    steady = grasp + [-0.0094, -0.0008, 0.0018]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def other_tissue_21_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 238–248.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Tilt to the measured pose at frame 248.
    tilt = grasp + [0.0193, 0.019, 0.0218]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9268, -0.3446, 0.1493], degrees=32.15)
    goto_pose(tilt, tilt_wrist)
    open_gripper()  # Estimated release at source frame 248
    withdraw = tilt + [0.0083, 0.005, -0.0053]
    goto_pose(withdraw, tilt_wrist)
    return tilt, tilt_wrist


def other_tissue_22_1(selected_object):
    # Left hand, source frames 258–264.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 258

    # Shift to the measured pose at frame 264.
    shift = grasp + [-0.0105, -0.0195, -0.0004]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.193, -0.1651, -0.9672], degrees=8.6)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_tissue_23_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 264–274.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 274.
    shift = grasp + [0.0004, -0.0224, -0.0122]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.9159, -0.1983, -0.3491], degrees=15.38)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def other_tissue_24_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 274–289.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 289.
    steady = grasp + [0.0017, 0.0109, -0.0012]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[0.8931, -0.1217, 0.4331], degrees=11.17)
    goto_pose(steady, steady_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, steady_wrist


def other_tissue_25_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 289–294.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Turn to the measured pose at frame 294.
    turn = grasp + [-0.0006, 0.0093, -0.0003]
    turn_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9612, -0.2156, 0.1723], degrees=14.57)
    goto_pose(turn, turn_wrist)
    # The observed interval ends with the object still near the hand.
    return turn, turn_wrist


def perform(held_position, held_wrist):
    object_tissue_1 = 'nearest'

    # Phase 1 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_1_1(object_tissue_1, held_position, held_wrist)

    # Phase 2 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_2_1(object_tissue_1, held_position, held_wrist)

    # Phase 3 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_3_1(object_tissue_1, held_position, held_wrist)

    # Phase 4 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_4_1(object_tissue_1, held_position, held_wrist)

    # Phase 5 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_5_1(object_tissue_1, held_position, held_wrist)

    # Phase 6 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_6_1(object_tissue_1, held_position, held_wrist)

    # Phase 7 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_7_1(object_tissue_1, held_position, held_wrist)

    # Phase 8 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_8_1(object_tissue_1, held_position, held_wrist)

    # Phase 9 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_9_1(object_tissue_1, held_position, held_wrist)

    # Phase 10 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_10_1(object_tissue_1, held_position, held_wrist)

    # Phase 11 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_11_1(object_tissue_1, held_position, held_wrist)

    # Phase 12 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_12_1(object_tissue_1, held_position, held_wrist)

    # Phase 13 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_13_1(object_tissue_1, held_position, held_wrist)

    # Phase 14 · left hand places the tissue on the right side of the table
    held_position, held_wrist = other_tissue_14_1(object_tissue_1, held_position, held_wrist)

    # Phase 15 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_15_1(object_tissue_1, held_position, held_wrist)

    # Phase 16 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_16_1(object_tissue_1, held_position, held_wrist)

    # Phase 17 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_17_1(object_tissue_1, held_position, held_wrist)

    # Phase 18 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_18_1(object_tissue_1, held_position, held_wrist)

    # Phase 19 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_19_1(object_tissue_1, held_position, held_wrist)

    # Phase 20 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_20_1(object_tissue_1, held_position, held_wrist)

    # Phase 21 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_21_1(object_tissue_1, held_position, held_wrist)

    # Phase 22 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_22_1(object_tissue_1)

    # Phase 23 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_23_1(object_tissue_1, held_position, held_wrist)

    # Phase 24 · left hand places the tissue on the table
    held_position, held_wrist = other_tissue_24_1(object_tissue_1, held_position, held_wrist)

    # Phase 25 · left hand picks up a piece of tissue from the table
    held_position, held_wrist = other_tissue_25_1(object_tissue_1, held_position, held_wrist)


perform(held_position, held_wrist)
