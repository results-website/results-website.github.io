import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 59–122.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 59

    # Stroke start to the measured pose at frame 80.
    stroke_start = grasp + [-0.02, -0.0545, -0.0448]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[0.9421, -0.0712, -0.3276], degrees=19.23)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([0.4025, 0.9154, 0.0])
    far_end = stroke_start + stroke_axis * 0.1177
    near_end = stroke_start + stroke_axis * -0.0085
    for _ in range(1):
        goto_pose(far_end, stroke_start_wrist)
        goto_pose(near_end, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 122.
    finish_stroke = grasp + [0.0185, 0.1334, 0.0684]
    finish_stroke_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8495, -0.4474, 0.2797], degrees=33.4)
    goto_pose(finish_stroke, finish_stroke_wrist)
    open_gripper()  # Estimated release at source frame 122
    withdraw = finish_stroke + [0.0604, 0.0652, -0.1094]
    goto_pose(withdraw, finish_stroke_wrist)


perform(selected_object)
