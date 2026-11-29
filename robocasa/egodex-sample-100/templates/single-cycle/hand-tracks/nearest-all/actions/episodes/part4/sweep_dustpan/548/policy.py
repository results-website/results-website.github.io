import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def strokes_brush_1_1(selected_object):
    # Right hand, source frames 121–728.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 121

    # Stroke start to the measured pose at frame 227.
    stroke_start = grasp + [-0.1312, -0.1598, 0.004]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[0.9946, 0.1041, 0.0027], degrees=33.13)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([0.7531, 0.6579, -0.0])
    far_end = stroke_start + stroke_axis * 0.2435
    near_end = stroke_start + stroke_axis * 0.0713
    advance_per_cycle = stroke_axis * -0.0679
    for cycle in range(5):
        goto_pose(far_end + cycle * advance_per_cycle, stroke_start_wrist)
        goto_pose(near_end + cycle * advance_per_cycle, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 728.
    finish_stroke = grasp + [-0.1728, -0.2092, 0.0651]
    finish_stroke_wrist = turn_from_grasp(grasp_wrist, axis=[0.7799, 0.6094, -0.1427], degrees=39.3)
    goto_pose(finish_stroke, finish_stroke_wrist)
    open_gripper()  # Estimated release at source frame 728
    withdraw = finish_stroke + [0.0008, -0.0005, -0.0006]
    goto_pose(withdraw, finish_stroke_wrist)
    return finish_stroke, finish_stroke_wrist


def strokes_brush_1_2(selected_object):
    # Right hand, source frames 849–910.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 849

    # Shift to the measured pose at frame 910.
    shift = grasp + [-0.0759, 0.1957, -0.0153]
    shift_wrist = turn_from_grasp(grasp_wrist, axis=[0.2321, -0.2758, 0.9328], degrees=29.51)
    goto_pose(shift, shift_wrist)
    open_gripper()  # Estimated release at source frame 910
    withdraw = shift + [0.0089, -0.0204, -0.0025]
    goto_pose(withdraw, shift_wrist)
    return shift, shift_wrist


def perform():
    object_brush_1 = 'proposed-1'

    # Phase 1 · brushes colorful beads on bedsheet to gather them
    held_position, held_wrist = strokes_brush_1_1(object_brush_1)
    held_position, held_wrist = strokes_brush_1_2(object_brush_1)

    # Phase 2 · brushes colorful beads from bedsheet into plate
    unresolved('strokes', 'brush', 'plate', 'No preceding acquisition establishes this hold.')


perform()
