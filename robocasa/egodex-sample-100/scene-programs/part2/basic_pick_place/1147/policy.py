import numpy as np

def perform(roles):
    item = roles["item"]
    target = roles["target"]
    if roles.get("source"):
        item = item + " at the " + roles["source"]
    region = ("inside floor of the " if roles["relation"] == "in"
              else "flat upper surface of the ") + target
    landing, _, _ = get_object_pose(region, return_bbox_extent=True)
    item_center, _, item_size = get_object_pose(item, return_bbox_extent=True)
    grasp, grip_q = sample_grasp_pose(item)
    bottom_to_grip = grasp[2] - (item_center[2] - item_size[2] / 2)
    up = np.array([0., 0., 1.])
    clearance = max(0.08, item_size[2])
    span = np.linalg.norm(landing[:2] - grasp[:2])
    clearance = max(clearance, 0.46 * span)
    open_gripper()
    goto_pose(grasp, grip_q, z_approach=clearance)
    close_gripper()
    goto_pose(grasp + clearance * up, grip_q)
    release = landing + (bottom_to_grip + 0.004) * up
    goto_pose(release + clearance * up, grip_q)
    goto_pose(release, grip_q)
    open_gripper()
    goto_pose(release + clearance * up, grip_q)

perform(roles)
