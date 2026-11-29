import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Right hand, source frames 20–106.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 20

    # Lift to the measured pose at frame 93.
    lift = grasp + [-0.0247, -0.0197, 0.083]
    lift_wrist = turn_from_grasp(grasp_wrist, axis=[0.8448, -0.521, -0.1219], degrees=22.48)
    goto_pose(lift, lift_wrist)

    # Tilt to the measured pose at frame 106.
    tilt = grasp + [-0.1215, 0.0338, -0.0669]
    tilt_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9863, -0.0666, 0.1509], degrees=52.87)
    goto_pose(tilt, tilt_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
