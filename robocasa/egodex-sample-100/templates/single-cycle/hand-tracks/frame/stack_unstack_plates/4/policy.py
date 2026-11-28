import numpy as np
from scipy.spatial.transform import Rotation

def turn_from_grasp(wrist, rotation_vector_deg):
    start = Rotation.from_quat(np.roll(wrist, -1))
    turn = Rotation.from_rotvec(rotation_vector_deg, degrees=True)
    return np.roll((turn * start).as_quat(), 1)

def perform():
    item = 'green plate'
    grasp, wrist = sample_grasp_pose(item)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()  # Source frame 36
    action_pose = grasp + [-0.0193, 0.079, -0.0083]
    action_wrist = turn_from_grasp(wrist, [-15.29, -11.05, 40.17])
    goto_pose(action_pose, action_wrist)
    release = grasp + [-0.018, 0.0752, -0.0069]
    release_wrist = turn_from_grasp(wrist, [-15.66, -5.39, 18.59])
    goto_pose(release, release_wrist)
    open_gripper()  # Source frame 74
    withdraw = release + [0.0137, -0.0306, 0.0044]
    goto_pose(withdraw, release_wrist)

perform()
