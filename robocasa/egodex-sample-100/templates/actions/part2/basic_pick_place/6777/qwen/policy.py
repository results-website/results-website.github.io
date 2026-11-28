import numpy as np
from scipy.spatial.transform import Rotation


def perform():
    item = 'green wooden piece'
    destination = 'white dustpan'
    grasp, wrist = sample_grasp_pose(item)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()

    center, _, size = get_object_pose(item, return_bbox_extent=True)
    tool_to_bottom = grasp[2] - (center[2] - size[2] / 2)
    landing, _, _ = get_object_pose('inside floor of the ' + destination, return_bbox_extent=True)
    receiver, _, extent = get_object_pose(destination, return_bbox_extent=True)
    demonstrated_lift = 0.098
    travel_height = max(grasp[2] + demonstrated_lift, receiver[2] + extent[2] / 2 + tool_to_bottom + 0.02)
    goto_pose([grasp[0], grasp[1], travel_height], wrist)
    lifted, _, _ = get_object_pose(item, return_bbox_extent=True)
    if lifted[2] < center[2] + 0.01:
        raise RuntimeError("Item did not lift with the gripper")

    above_destination = [landing[0], landing[1], travel_height]
    goto_pose(above_destination, wrist)
    goto_pose(landing + [0, 0, tool_to_bottom + 0.004], wrist)
    open_gripper()
    goto_pose(above_destination, wrist)


perform()
