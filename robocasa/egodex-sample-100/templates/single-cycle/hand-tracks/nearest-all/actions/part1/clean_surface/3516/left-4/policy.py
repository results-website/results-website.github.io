import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 132–162.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Stroke start to the measured pose at frame 142.
    stroke_start = grasp + [-0.0615, -0.025, 0.0]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[-0.1048, -0.4988, -0.8604], degrees=12.97)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([0.9155, 0.4022, -0.0])
    far_end = stroke_start + stroke_axis * 0.0518
    near_end = stroke_start + stroke_axis * 0.017
    for _ in range(1):
        goto_pose(far_end, stroke_start_wrist)
        goto_pose(near_end, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 162.
    finish_stroke = grasp + [0.0057, -0.0002, -0.0018]
    goto_pose(finish_stroke, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
