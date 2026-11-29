import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 66–111.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Stroke start to the measured pose at frame 69.
    stroke_start = grasp + [-0.0315, -0.0238, 0.0021]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[0.1676, 0.06, -0.984], degrees=11.16)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([0.4078, 0.9131, -0.0])
    far_end = stroke_start + stroke_axis * 0.0937
    near_end = stroke_start + stroke_axis * -0.0091
    advance_per_cycle = stroke_axis * -0.0324
    for cycle in range(2):
        goto_pose(far_end + cycle * advance_per_cycle, stroke_start_wrist)
        goto_pose(near_end + cycle * advance_per_cycle, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 111.
    finish_stroke = grasp + [0.0391, 0.1677, 0.0834]
    finish_stroke_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4425, -0.6187, 0.6492], degrees=43.32)
    goto_pose(finish_stroke, finish_stroke_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
