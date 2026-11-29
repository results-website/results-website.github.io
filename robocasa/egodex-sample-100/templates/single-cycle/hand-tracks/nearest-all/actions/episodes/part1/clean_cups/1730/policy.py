import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_blue_cup_1_1(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–5.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lift to the measured pose at frame 5.
    lift = grasp + [0.0012, -0.0039, 0.0491]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.967, -0.2442, -0.0726], degrees=22.32)
    goto_pose(lift, lift_wrist)
    open_gripper()  # Estimated release at source frame 5
    withdraw = lift + [0.0243, -0.0322, 0.0458]
    goto_pose(withdraw, lift_wrist)
    return lift, lift_wrist


def perform():
    object_blue_cup_1 = 'nearest'

    # Phase 1 · picks up blue cup
    unresolved('carry', 'blue cup', 'none', 'The next acquisition overlaps the preceding measured contact.')

    # Phase 2 · twists blue cup
    unresolved('operate_fixture', 'blue cup', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 3 · twists blue cup again
    unresolved('operate_fixture', 'blue cup', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 4 · twists blue cup again
    unresolved('operate_fixture', 'blue cup', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 5 · twists blue cup again
    unresolved('operate_fixture', 'blue cup', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 6 · carries blue cup to left side
    unresolved('carry', 'blue cup', 'none', 'No preceding acquisition establishes this hold.')

    # Phase 7 · places blue cup on table
    unresolved('carry', 'blue cup', 'none', 'No preceding acquisition establishes this hold.')


perform()
