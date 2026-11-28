import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    tool = 'USB plug'
    target = 'USB port'
    # Demonstration frames 0–0
    grasp, q = sample_grasp_pose(tool)
    open_gripper()
    goto_pose(grasp, q, z_approach=0.06)
    close_gripper()
    # Demonstration frames 0–66
    end, _, _ = get_object_pose('inner' + " end of " + target, return_bbox_extent=True)
    slide_toward(grasp, q, end, distance=0.2186)
    # Demonstration frames 66–66
    open_gripper()


def slide_toward(grasp,q,end,distance):
    delta=end-grasp
    length=np.linalg.norm(delta)
    if length>0.001:
        goto_pose(grasp+delta*(min(distance,length)/length),q)


perform()
