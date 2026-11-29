import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 19–87.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 19

    # Lift to the measured pose at frame 25.
    lift = grasp + [-0.0283, 0.06, 0.045]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7449, -0.6199, -0.2466], degrees=44.31)
    goto_pose(lift, lift_wrist)

    # Carry to the measured pose at frame 28.
    carry = grasp + [-0.0519, 0.1251, 0.0466]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7824, -0.5941, -0.1866], degrees=81.33)
    goto_pose(carry, carry_wrist)

    # Lower to the measured pose at frame 44.
    lower = grasp + [-0.0524, 0.1824, -0.0261]
    lower_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8731, -0.4863, 0.0362], degrees=97.5)
    goto_pose(lower, lower_wrist)

    # Return wrist to the measured pose at frame 51.
    return_wrist = grasp + [-0.0762, 0.1975, -0.0164]
    return_wrist_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7912, -0.5532, 0.2608], degrees=78.0)
    goto_pose(return_wrist, return_wrist_wrist)

    # Carry to the measured pose at frame 87.
    carry = grasp + [-0.0468, 0.1518, -0.017]
    carry_wrist = turn_from_grasp(grasp_wrist, axis=[-0.7219, -0.5419, 0.4304], degrees=46.84)
    goto_pose(carry, carry_wrist)
    open_gripper()  # Estimated release at source frame 87
    withdraw = carry + [0.0008, -0.0035, 0.007]
    goto_pose(withdraw, carry_wrist)


perform(selected_object)
