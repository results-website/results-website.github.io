import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_paper_1_1(selected_object):
    # Left hand, source frames 296–296.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 296
    # The observed interval ends with the object still near the hand.
    return grasp, grasp_wrist


def carry_paper_2_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 296–314.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 314.
    shift = grasp + [-0.0273, -0.0224, 0.0149]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.719, 0.3899, -0.5753], degrees=17.26)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def carry_paper_3_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 314–333.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 321.
    lift = grasp + [-0.0429, -0.0348, 0.0518]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8125, 0.2354, -0.5333], degrees=28.33)
    goto_pose(lift, lift_wrist)

    # Lower to the measured pose at frame 333.
    lower = grasp + [-0.0331, -0.1244, -0.011]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5109, 0.7952, -0.3265], degrees=32.0)
    goto_pose(lower, lower_wrist)
    # The observed interval ends with the object still near the hand.
    return lower, lower_wrist


def perform():
    object_paper_1 = 'nearest'

    # Phase 19 · Both hands move the papers to the left side of the table.
    held_position, held_wrist = carry_paper_1_1(object_paper_1)

    # Phase 20 · Both hands move the papers to the right side of the table.
    held_position, held_wrist = carry_paper_2_1(object_paper_1, held_position, held_wrist)

    # Phase 21 · Both hands move the papers to the left side of the table.
    held_position, held_wrist = carry_paper_3_1(object_paper_1, held_position, held_wrist)


perform()
