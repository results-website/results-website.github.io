import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    tool = 'food item'
    target = 'food basket'
    # Demonstration frames 0–25
    grasp, q = sample_grasp_pose(tool)
    open_gripper()
    goto_pose(grasp, q, z_approach=0.06)
    close_gripper()
    # Demonstration frames 25–35
    surface, _, _ = get_object_pose("landing surface of " + target, return_bbox_extent=True)
    center, _, extent = get_object_pose(tool, return_bbox_extent=True)
    height_to_bottom = grasp[2] - (center[2] - extent[2] / 2)
    clearance = max(0.0714, surface[2] + height_to_bottom + 0.065 - grasp[2], 0.055)
    lift = grasp + np.array([0., 0., clearance])
    goto_pose(lift, q)
    # Demonstration frames 35–61
    destination = np.array([surface[0], surface[1], lift[2]])
    travel = destination[:2] - lift[:2]
    side = np.array([-travel[1], travel[0], 0.]) / max(np.linalg.norm(travel), 1e-6)
    goto_pose((lift + destination) / 2 + side * 0.0247, q)
    goto_pose(destination, q)
    # Demonstration frames 61–61
    place = surface + np.array([0., 0., height_to_bottom + 0.004])
    goto_pose(place, q)
    open_gripper()
    goto_pose(destination, q)


perform()
