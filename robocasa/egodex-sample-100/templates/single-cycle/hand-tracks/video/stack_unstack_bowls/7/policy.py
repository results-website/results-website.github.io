import numpy as np
from scipy.spatial.transform import Rotation

def turn_from_grasp(wrist, rotation_vector_deg):
    start = Rotation.from_quat(np.roll(wrist, -1))
    turn = Rotation.from_rotvec(rotation_vector_deg, degrees=True)
    return np.roll((turn * start).as_quat(), 1)

def perform():
    item = 'purple bowl'
    grasp, wrist = sample_grasp_pose(item)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()  # Source frame 101
    release = grasp + [-0.1469, -0.1752, -0.0272]
    release_wrist = turn_from_grasp(wrist, [27.94, -12.64, 12.89])
    goto_pose(release, release_wrist)
    open_gripper()  # Source frame 162
    withdraw = release + [-0.0215, -0.0076, -0.0363]
    goto_pose(withdraw, release_wrist)

perform()
