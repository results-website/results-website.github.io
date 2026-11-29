import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def use_tool_yellow_cup_2_1(selected_object):
    # Left hand, source frames 22–56.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 22

    # Tilt to the measured pose at frame 56.
    tilt = grasp + [-0.0067, -0.1004, 0.0652]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[0.862, -0.4876, -0.1384], degrees=93.37)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.
    return tilt, tilt_wrist


def perform():
    object_yellow_cup_1 = 'nearest'

    # Phase 1 · picks up the yellow cup
    unresolved('carry', 'yellow cup', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · pours water from the yellow cup into the gray tray
    held_position, held_wrist = use_tool_yellow_cup_2_1(object_yellow_cup_1)
    raise RuntimeError('Phase 2: The tool’s effect on its target is unmeasured.')


perform()
