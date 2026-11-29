import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 51–91.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Stroke start to the measured pose at frame 61.
    stroke_start = grasp + [-0.0155, 0.0402, -0.017]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[-0.5237, 0.0439, 0.8508], degrees=13.88)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([0.4487, -0.8937, -0.0])
    far_end = stroke_start + stroke_axis * 0.0522
    near_end = stroke_start + stroke_axis * 0.0001
    for _ in range(1):
        goto_pose(far_end, stroke_start_wrist)
        goto_pose(near_end, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 91.
    finish_stroke = grasp + [0.0143, -0.0013, -0.025]
    finish_stroke_wrist = turn_from_grasp(grasp_wrist, axis=[0.2249, 0.9727, 0.0579], degrees=10.54)
    goto_pose(finish_stroke, finish_stroke_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
