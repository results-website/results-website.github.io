import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    slider = 'white USB'
    guide = 'port'
    grasp, wrist = sample_grasp_pose(slider)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()

    end, _, _ = get_object_pose("inner end of " + guide, return_bbox_extent=True)
    slide_toward(grasp, wrist, end, distance=0.195)
    open_gripper()


def slide_toward(grasp,q,end,distance):
    delta=end-grasp
    length=np.linalg.norm(delta)
    if length>0.001:
        goto_pose(grasp+delta*(min(distance,length)/length),q)



perform()
