import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    # Maintain supporting contact during manipulation.
    brace, brace_q = sample_grasp_pose('case body')
    open_gripper_arm0()
    goto_pose_arm0(brace, brace_q, z_approach=0.05)
    close_gripper_arm0()

    tool = 'zipper pull'
    target = 'zipper track'
    # Demonstration frames 0–200
    grasp, q = sample_grasp_pose(tool)
    open_gripper_arm1()
    goto_pose_arm1(grasp, q, z_approach=0.06)
    close_gripper_arm1()
    # Demonstration frames 200–261
    end, _, _ = get_object_pose('inner' + " end of " + target, return_bbox_extent=True)
    slide_toward(grasp, q, end, distance=0.127)
    # Demonstration frames 261–261
    open_gripper_arm1()


    # Release after the working hand finishes.
    open_gripper_arm0()


def slide_toward(grasp,q,end,distance):
    delta=end-grasp
    length=np.linalg.norm(delta)
    if length>0.001:
        goto_pose_arm1(grasp+delta*(min(distance,length)/length),q)


perform()
