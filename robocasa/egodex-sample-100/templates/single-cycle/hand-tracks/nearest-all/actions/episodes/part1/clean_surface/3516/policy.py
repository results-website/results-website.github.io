import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def strokes_sponge_1_1(selected_object, held_position, held_wrist):
    # Left hand, source frames 0–299.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Stroke start to the measured pose at frame 12.
    stroke_start = grasp + [-0.0699, -0.0176, -0.0054]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[0.4027, 0.0836, -0.9115], degrees=12.44)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([0.8694, 0.4941, -0.0])
    far_end = stroke_start + stroke_axis * 0.077
    near_end = stroke_start + stroke_axis * 0.0135
    advance_per_cycle = stroke_axis * 0.0029
    for cycle in range(13):
        goto_pose(far_end + cycle * advance_per_cycle, stroke_start_wrist)
        goto_pose(near_end + cycle * advance_per_cycle, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 299.
    finish_stroke = grasp + [0.0214, 0.0311, -0.0023]
    goto_pose(finish_stroke, grasp_wrist)
    # The observed interval ends with the object still near the hand.
    return finish_stroke, grasp_wrist


def perform(held_position, held_wrist):
    object_sponge_1 = 'nearest'

    # Phase 1 · left hand rubs sponge on table surface while right hand holds spray bottle
    held_position, held_wrist = strokes_sponge_1_1(object_sponge_1, held_position, held_wrist)
    raise RuntimeError('Phase 1: The second hand’s contribution is unresolved.')


perform(held_position, held_wrist)
