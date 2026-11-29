import numpy as np
from scipy.spatial.transform import Rotation


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def carry_device_5_1(selected_object):
    # Right hand, source frames 734–747.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 734

    # Shift to the measured pose at frame 747.
    shift = grasp + [-0.1077, -0.0572, -0.0179]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.452, 0.8913, 0.0355], degrees=37.17)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 747
    withdraw = shift + [-0.0092, -0.0027, -0.0021]
    goto_pose(withdraw, shift_wrist)
    return shift, shift_wrist


def perform():
    object_device_1 = 'proposed-2'

    # Phase 1 · picks up the screwdriver
    unresolved('use_tool', 'screwdriver', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · uses the screwdriver to unscrew the bolt
    unresolved('use_tool', 'screwdriver', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · removes the bolt from the device
    unresolved('carry', 'bolt', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · places the bolt on the table
    unresolved('carry', 'bolt', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · lifts the device off the table
    held_position, held_wrist = carry_device_5_1(object_device_1)


perform()
