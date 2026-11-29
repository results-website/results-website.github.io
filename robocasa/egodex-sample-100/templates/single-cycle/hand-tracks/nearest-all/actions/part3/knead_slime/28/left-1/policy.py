import numpy as np
from scipy.spatial.transform import Rotation


def turn_from_grasp(grasp_wrist, axis, degrees):
    start = Rotation.from_quat(np.roll(grasp_wrist, -1))
    turn = Rotation.from_rotvec(np.asarray(axis) * degrees, degrees=True)
    return np.roll((turn * start).as_quat(), 1)


def perform(selected_object, held_position, held_wrist):
    # Left hand, source frames 81–91.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Steady to the measured pose at frame 91.
    steady = grasp + [-0.0057, -0.0117, 0.0105]
    steady_wrist = turn_from_grasp(grasp_wrist, axis=[-0.9114, 0.1702, -0.3746], degrees=12.57)
    goto_pose(steady, steady_wrist)
    # This fragment ends during the inferred hold.


perform(selected_object, held_position, held_wrist)
