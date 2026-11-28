import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    # Maintain supporting contact during manipulation.
    brace, brace_q = sample_grasp_pose('cup body')
    open_gripper_arm0()
    goto_pose_arm0(brace, brace_q, z_approach=0.05)
    close_gripper_arm0()

    tool = 'cup lid'
    target = 'clear table patch'
    # Demonstration frames 0–51
    grasp, q = sample_grasp_pose(tool)
    open_gripper_arm1()
    goto_pose_arm1(grasp, q, z_approach=0.06)
    close_gripper_arm1()
    # Demonstration frames 51–51
    surface, _, _ = get_object_pose("landing surface of " + target, return_bbox_extent=True)
    center, _, extent = get_object_pose(tool, return_bbox_extent=True)
    height_to_bottom = grasp[2] - (center[2] - extent[2] / 2)
    clearance = max(0.0, surface[2] + height_to_bottom + 0.065 - grasp[2], 0.055)
    lift = grasp + np.array([0., 0., clearance])
    goto_pose_arm1(lift, q)
    # Demonstration frames 51–69
    destination = np.array([surface[0], surface[1], lift[2]])
    travel = destination[:2] - lift[:2]
    side = np.array([-travel[1], travel[0], 0.]) / max(np.linalg.norm(travel), 1e-6)
    goto_pose_arm1((lift + destination) / 2 + side * 0.0, q)
    goto_pose_arm1(destination, q)
    # Demonstration frames 69–69
    place = surface + np.array([0., 0., height_to_bottom + 0.004])
    goto_pose_arm1(place, q)
    open_gripper_arm1()
    goto_pose_arm1(destination, q)


    # Release after the working hand finishes.
    open_gripper_arm0()


perform()
