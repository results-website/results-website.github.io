import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 0–299.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Stroke start to the measured pose at frame 43.
    stroke_start = grasp + [-0.012, 0.0115, 0.0157]
    goto_pose(stroke_start, grasp_wrist)

    stroke_axis = np.array([0.4956, -0.8686, -0.0])
    far_end = stroke_start + stroke_axis * 0.043
    near_end = stroke_start + stroke_axis * -0.0105
    for _ in range(8):
        goto_pose(far_end, grasp_wrist)
        goto_pose(near_end, grasp_wrist)

    # Finish stroke to the measured pose at frame 299.
    finish_stroke = grasp + [-0.0002, -0.0101, 0.0209]
    finish_stroke_wrist = turn_from_grasp(grasp_wrist, axis=[0.9825, -0.1627, 0.091], degrees=10.88)
    goto_pose(finish_stroke, finish_stroke_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
