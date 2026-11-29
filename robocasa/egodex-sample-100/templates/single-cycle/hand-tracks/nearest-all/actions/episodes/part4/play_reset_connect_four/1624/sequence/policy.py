import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_red_disc_1_1(selected_object):
    # Left hand, source frames 24–24.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 24
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def carry_yellow_disc_2_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 24–37.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 37.
    shift = grasp + [0.0191, -0.0122, -0.0164]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1381, -0.8985, -0.4166], degrees=17.02)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def carry_red_disc_3_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 37–49.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 49.
    steady = grasp + [-0.0001, -0.0005, 0.0017]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def carry_yellow_disc_4_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 49–61.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 61.
    steady = grasp + [0.0008, 0.0009, 0.0007]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def carry_red_disc_5_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 61–73.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 73.
    steady = grasp + [0.0009, 0.0007, 0.0006]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def carry_yellow_disc_6_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 73–83.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 83.
    steady = grasp + [0.0004, 0.0002, -0.0001]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def carry_red_disc_7_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 83–95.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 95.
    steady = grasp + [-0.0003, 0.0018, -0.0009]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def carry_yellow_disc_8_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 95–98.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 98.
    steady = grasp + [-0.0025, -0.006, 0.0053]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8047, 0.5307, 0.2659], degrees=9.85)
    goto_pose(steady, steady_wrist)
    open_gripper()  # Estimated release at source frame 98
    withdraw = steady + [-0.0332, 0.0424, 0.0689]
    goto_pose(withdraw, steady_wrist)
    return steady, steady_wrist


def perform():
    object_red_disc_1 = 'nearest'

    # Phase 2 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    held_position, held_wrist = carry_red_disc_1_1(object_red_disc_1)

    # Phase 3 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    held_position, held_wrist = carry_yellow_disc_2_1(object_red_disc_1, held_position, held_wrist)

    # Phase 4 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    held_position, held_wrist = carry_red_disc_3_1(object_red_disc_1, held_position, held_wrist)

    # Phase 5 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    held_position, held_wrist = carry_yellow_disc_4_1(object_red_disc_1, held_position, held_wrist)

    # Phase 6 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    held_position, held_wrist = carry_red_disc_5_1(object_red_disc_1, held_position, held_wrist)

    # Phase 7 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    held_position, held_wrist = carry_yellow_disc_6_1(object_red_disc_1, held_position, held_wrist)

    # Phase 8 · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    held_position, held_wrist = carry_red_disc_7_1(object_red_disc_1, held_position, held_wrist)

    # Phase 9 · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    held_position, held_wrist = carry_yellow_disc_8_1(object_red_disc_1, held_position, held_wrist)


perform()
