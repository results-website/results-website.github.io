import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object):
    # Left hand, source frames 296–536.
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=0.06)
    close_gripper()  # Estimated acquisition at source frame 296

    # Stroke start to the measured pose at frame 350.
    stroke_start = grasp + [-0.0021, -0.2119, 0.0172]
    stroke_start_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4223, 0.2348, -0.8755], degrees=18.4)
    goto_pose(stroke_start, stroke_start_wrist)

    stroke_axis = np.array([-0.0507, 0.9987, -0.0])
    far_end = stroke_start + stroke_axis * 0.1948
    near_end = stroke_start + stroke_axis * 0.0082
    advance_per_cycle = stroke_axis * 0.0141
    for cycle in range(2):
        goto_pose(far_end + cycle * advance_per_cycle, stroke_start_wrist)
        goto_pose(near_end + cycle * advance_per_cycle, stroke_start_wrist)
    goto_pose(far_end + 2 * advance_per_cycle, stroke_start_wrist)

    # Finish stroke to the measured pose at frame 536.
    finish_stroke = grasp + [-0.0169, -0.1695, 0.0393]
    finish_stroke_wrist = turn_from_grasp(grasp_wrist, axis=[-0.4005, 0.812, -0.4245], degrees=37.03)
    goto_pose(finish_stroke, finish_stroke_wrist)
    open_gripper()  # Estimated release at source frame 536
    withdraw = finish_stroke + [0.0086, -0.0427, -0.022]
    goto_pose(withdraw, finish_stroke_wrist)


perform(selected_object)
