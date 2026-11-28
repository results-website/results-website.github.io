import numpy as np
from scipy.spatial.transform import Rotation

def turn_from_grasp(wrist, rotation_vector_deg):
    start = Rotation.from_quat(np.roll(wrist, -1))
    turn = Rotation.from_rotvec(rotation_vector_deg, degrees=True)
    return np.roll((turn * start).as_quat(), 1)

def perform():
    item = 'white remote control'
    grasp, wrist = sample_grasp_pose(item)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()  # Source frame 35
    action_pose = grasp + [-0.0302, 0.0217, 0.0257]
    action_wrist = turn_from_grasp(wrist, [-2.58, -35.36, 2.98])
    goto_pose(action_pose, action_wrist)
    release = grasp + [-0.0113, 0.0119, 0.0085]
    release_wrist = turn_from_grasp(wrist, [-11.6, 2.84, -0.02])
    goto_pose(release, release_wrist)
    open_gripper()  # Source frame 94
    withdraw = release + [0.026, -0.069, -0.019]
    goto_pose(withdraw, release_wrist)

perform()
