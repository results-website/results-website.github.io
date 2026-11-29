import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def strokes_sponge_1_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–294.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Stroke start to the measured pose at frame 5.
    stroke_start = grasp + [0.0425, 0.04, -0.0031]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[-0.0733, 0.0446, 0.9963], degrees=13.91)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([-0.3789, -0.9254, -0.0])
    far_end = stroke_start + stroke_axis * 0.0564
    near_end = stroke_start + stroke_axis * -0.0661
    advance_per_cycle = stroke_axis * -0.0059
    for cycle in range(10):
        goto_pose(far_end + cycle * advance_per_cycle, stroke_start_wrist)
        goto_pose(near_end + cycle * advance_per_cycle, stroke_start_wrist)
    goto_pose(far_end + 10 * advance_per_cycle, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 294.
    finish_stroke = grasp + [0.0495, 0.2311, 0.0951]
    finish_stroke_wrist = turn_from_grasp(grasp_wrist, axis=[-0.8871, -0.0624, 0.4573], degrees=82.23)
    goto_pose(finish_stroke, finish_stroke_wrist)
    # The observed interval ends with the object still near the hand.
    return finish_stroke, finish_stroke_wrist


def perform(held_position, held_wrist):
    object_sponge_1 = 'proposed-1'

    # Phase 1 · left hand rubs the table surface with the sponge while right hand holds spray bottle
    held_position, held_wrist = strokes_sponge_1_1(object_sponge_1, held_position, held_wrist)
    raise RuntimeError('Phase 1: The second hand’s contribution is unresolved.')


perform(held_position, held_wrist)
