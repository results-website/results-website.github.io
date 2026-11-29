import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def carry_remote_control_1_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 5–10.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Shift to the measured pose at frame 10.
    shift = grasp + [-0.0196, -0.0244, 0.0178]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.6439, -0.7498, 0.1521], degrees=9.54)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 10
    return shift, shift_wrist


def carry_remote_control_7_1(selected_object):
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


def perform(held_position, held_wrist):
    object_remote_control_1 = 'nearest'

    # Phase 1 · Hand picks up the remote control.
    held_position, held_wrist = carry_remote_control_1_1(object_remote_control_1, held_position, held_wrist)

    # Phase 2 · Hand presses buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 3 · Hand puts down the remote control.
    unresolved('carry', 'remote control', 'none', 'No preceding acquisition establishes this hold.')

    # Phase 4 · Hand presses buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 5 · Hand puts down the remote control.
    unresolved('carry', 'remote control', 'none', 'No preceding acquisition establishes this hold.')

    # Phase 6 · Hand presses buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 7 · Hand puts down the remote control.
    held_position, held_wrist = carry_remote_control_7_1(object_remote_control_1)

    # Phase 8 · Hand presses buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 9 · Hand puts down the remote control.
    unresolved('carry', 'remote control', 'none', 'The hand track has an unrepresented gap since the preceding motion.')

    # Phase 10 · Hand presses buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 11 · Hand puts down the remote control.
    unresolved('carry', 'remote control', 'none', 'The near hand did not translate 2 cm.')

    # Phase 12 · Hand presses buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 13 · Hand puts down the remote control.
    unresolved('carry', 'remote control', 'none', 'The near hand did not translate 2 cm.')

    # Phase 14 · Hand presses buttons on the remote control.
    unresolved('operate_fixture', 'remote control', 'none', 'The device needs a tracked joint and a measured change of state.')

    # Phase 15 · Hand puts down the remote control.
    unresolved('carry', 'remote control', 'none', 'The near hand did not translate 2 cm.')


perform(held_position, held_wrist)
