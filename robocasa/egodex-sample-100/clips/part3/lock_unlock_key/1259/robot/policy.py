import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    tool = 'key bow'
    target = 'lock spindle'
    # Demonstration frames 0–0
    grasp, q = sample_grasp_pose(tool)
    open_gripper()
    goto_pose(grasp, q, z_approach=0.06)
    close_gripper()
    # Demonstration frames 0–43
    center, axes, _ = get_object_pose(target, return_bbox_extent=True)
    turn_about_spindle(grasp, q, center, axes, degrees=41.0)
    # Demonstration frames 43–43
    open_gripper()


def turn_about_spindle(grasp, q, center, axes, degrees):
    axis=Rotation.from_quat(np.roll(axes,-1)).apply([0.,0.,1.])
    initial=Rotation.from_quat(np.roll(q,-1))
    for angle in np.linspace(0.,degrees,max(2,int(np.ceil(abs(degrees)/15))+1))[1:]:
        rotation=Rotation.from_rotvec(axis*np.deg2rad(angle))
        goto_pose(center+rotation.apply(grasp-center),np.roll((rotation*initial).as_quat(),1))


perform()
