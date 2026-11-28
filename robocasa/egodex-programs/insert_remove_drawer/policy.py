import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    tool = 'drawer pull'
    target = 'drawer guide'
    # Demonstration frames 0–59
    grasp, q = sample_grasp_pose(tool)
    open_gripper()
    goto_pose(grasp, q, z_approach=0.06)
    close_gripper()
    # Demonstration frames 59–83
    end, _, _ = get_object_pose('outer' + " end of " + target, return_bbox_extent=True)
    slide_toward(grasp, q, end, distance=0.1307)
    # Demonstration frames 83–83
    open_gripper()


def slide_toward(grasp,q,end,distance):
    delta=end-grasp
    length=np.linalg.norm(delta)
    if length>0.001:
        goto_pose(grasp+delta*(min(distance,length)/length),q)


perform()
