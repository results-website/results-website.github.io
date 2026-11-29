import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 0–85.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Tilt to the measured pose at frame 27.
    tilt = grasp + [-0.0306, 0.1236, -0.1021]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9207, 0.3532, 0.166], degrees=70.49)
    goto_pose(tilt, tilt_wrist)

    # Shift to the measured pose at frame 61.
    shift = grasp + [-0.0404, 0.1805, -0.0808]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.338, 0.4784, 0.8105], degrees=48.49)
    goto_pose(shift, shift_wrist)

    # Shift to the measured pose at frame 85.
    shift = grasp + [-0.0013, -0.0176, -0.047]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2745, 0.9474, -0.1644], degrees=33.59)
    goto_pose(shift, shift_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
