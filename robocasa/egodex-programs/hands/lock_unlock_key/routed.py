import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    # Maintain supporting contact during manipulation.
    brace, brace_q = sample_grasp_pose('lock body')
    open_gripper_arm0()
    goto_pose_arm0(brace, brace_q, z_approach=0.05)
    close_gripper_arm0()

    tool = 'key bow'
    target = 'lock spindle'
    # Demonstration frames 46–120
    grasp, q = sample_grasp_pose(tool)
    open_gripper_arm1()
    goto_pose_arm1(grasp, q, z_approach=0.06)
    close_gripper_arm1()
    # Demonstration frames 120–136
    center, axes, _ = get_object_pose(target, return_bbox_extent=True)
    turn_about_spindle(grasp, q, center, axes, degrees=80.1)
    # Demonstration frames 136–136
    open_gripper_arm1()


    # Release after the working hand finishes.
    open_gripper_arm0()


def turn_about_spindle(grasp, q, center, axes, degrees):
    axis=Rotation.from_quat(np.roll(axes,-1)).apply([0.,0.,1.])
    initial=Rotation.from_quat(np.roll(q,-1))
    for angle in np.linspace(0.,degrees,max(2,int(np.ceil(abs(degrees)/15))+1))[1:]:
        rotation=Rotation.from_rotvec(axis*np.deg2rad(angle))
        goto_pose_arm1(center+rotation.apply(grasp-center),np.roll((rotation*initial).as_quat(),1))


perform()
