import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 30–66.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Stroke start to the measured pose at frame 35.
    stroke_start = grasp + [0.0452, 0.0133, -0.0011]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[0.0266, -0.2, 0.9794], degrees=16.55)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([-0.9625, -0.2712, -0.0])
    far_end = stroke_start + stroke_axis * 0.054
    near_end = stroke_start + stroke_axis * -0.0141
    for _ in range(1):
        goto_pose(far_end, stroke_start_wrist)
        goto_pose(near_end, stroke_start_wrist)
    goto_pose(far_end, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 66.
    finish_stroke = grasp + [0.0386, 0.0062, 0.0054]
    finish_stroke_wrist = turn_from_grasp(grasp_wrist, axis=[-0.2911, 0.12, 0.9491], degrees=14.26)
    goto_pose(finish_stroke, finish_stroke_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
