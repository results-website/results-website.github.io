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
    close_gripper()  # Source frame 19
    release = grasp + [-0.0001, -0.0014, 0.0008]
    release_wrist = turn_from_grasp(wrist, [3.16, -8.26, -15.41])
    goto_pose(release, release_wrist)
    open_gripper()  # Source frame 23
    withdraw = release + [-0.0003, -0.0252, 0.008]
    goto_pose(withdraw, release_wrist)

perform()
