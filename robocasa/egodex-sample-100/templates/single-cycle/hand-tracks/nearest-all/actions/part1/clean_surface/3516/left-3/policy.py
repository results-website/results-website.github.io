import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 81–111.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Stroke start to the measured pose at frame 91.
    stroke_start = grasp + [0.0728, 0.0286, -0.0008]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[0.0904, 0.0139, 0.9958], degrees=18.7)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([-0.9126, -0.4088, -0.0])
    far_end = stroke_start + stroke_axis * 0.0686
    near_end = stroke_start + stroke_axis * -0.0012
    for _ in range(1):
        goto_pose(far_end, stroke_start_wrist)
        goto_pose(near_end, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 111.
    finish_stroke = grasp + [0.0104, 0.007, -0.0007]
    goto_pose(finish_stroke, grasp_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
