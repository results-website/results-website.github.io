import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_plastic_bag_6_1(selected_object):
    # Right hand, source frames 88–121.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 88

    # Shift to the measured pose at frame 110.
    shift = grasp + [-0.1175, -0.0452, 0.0354]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5211, -0.7762, 0.3549], degrees=51.28)
    goto_pose(shift, shift_wrist)

    # Shift to the measured pose at frame 121.
    shift = grasp + [-0.0773, -0.109, 0.0116]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4942, -0.8575, 0.1427], degrees=42.39)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.
    return shift, shift_wrist


def carry_plastic_bag_7_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 121–127.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 127.
    shift = grasp + [-0.028, 0.0402, 0.0211]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8748, 0.0391, 0.4829], degrees=16.61)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 127
    withdraw = shift + [-0.0202, 0.0321, -0.0091]
    goto_pose(withdraw, shift_wrist)
    return shift, shift_wrist


def carry_plastic_bag_7_2(selected_object):
    # Right hand, source frames 154–160.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 154

    # Steady to the measured pose at frame 160.
    steady = grasp + [-0.0, -0.0085, 0.0029]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return steady, grasp_wrist


def perform():
    object_plastic_bag_1 = 'nearest'

    # Phase 1 · picks up rubber duck
    unresolved('carry', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · moves rubber duck toward plastic bag
    unresolved('carry', 'rubber duck', 'plastic bag', 'The named object has no unique matching mask track.')

    # Phase 3 · places rubber duck inside plastic bag
    unresolved('carry', 'rubber duck', 'plastic bag', 'The named object has no unique matching mask track.')

    # Phase 4 · picks up small box
    unresolved('carry', 'small box', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · places small box inside plastic bag
    unresolved('carry', 'small box', 'plastic bag', 'The named object has no unique matching mask track.')

    # Phase 6 · picks up plastic bag
    held_position, held_wrist = carry_plastic_bag_6_1(object_plastic_bag_1)

    # Phase 7 · holds plastic bag with both hands, adjusts position
    held_position, held_wrist = carry_plastic_bag_7_1(object_plastic_bag_1, held_position, held_wrist)
    held_position, held_wrist = carry_plastic_bag_7_2(object_plastic_bag_1)


perform()
