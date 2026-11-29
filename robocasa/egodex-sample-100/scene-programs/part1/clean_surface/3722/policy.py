from scipy.spatial.transform import Rotation
import numpy as np

def perform(roles):
    item = roles["item"]
    target = roles["target"]
    surface, surface_q, extent = get_object_pose(
        "flat upper surface of the " + target, return_bbox_extent=True)
    item_center, _, item_size = get_object_pose(item, return_bbox_extent=True)
    grasp, grip_q = sample_grasp_pose(item)
    bottom_to_grip = grasp[2] - (item_center[2] - item_size[2] / 2)
    up = np.array([0., 0., 1.])
    clearance = max(0.08, item_size[2])
    # The horizontal stroke follows the long axis of the observed surface.
    surface_frame = Rotation.from_quat(np.roll(surface_q, -1)).as_matrix()
    long_edge = int(np.argmax(extent[:2]))
    axis = surface_frame[:, long_edge]
    across = np.cross(up, axis)
    margin = np.linalg.norm(item_size[:2]) / 2
    along_room = max(extent[:2]) / 2 - margin
    across_room = min(extent[:2]) / 2 - margin
    if min(along_room, across_room) <= 0:
        raise ValueError("The wiping tool does not fit the observed region.")
    contact = surface + (bottom_to_grip - 0.003) * up

    def surface_point(along, lateral):
        side = np.clip(lateral * along_room, -across_room, across_room)
        return contact + along * along_room * axis + side * across
    open_gripper()
    goto_pose(grasp, grip_q, z_approach=clearance)
    close_gripper()
    goto_pose(grasp + clearance * up, grip_q)
    start_1 = surface_point(-1.0, -0.061)
    end_1 = surface_point(0.569, -0.25)
    goto_pose(start_1 + clearance * up, grip_q)
    goto_pose(start_1, grip_q)
    for _ in range(3):
        goto_pose(end_1, grip_q)
        goto_pose(start_1, grip_q)
    start_2 = surface_point(-0.706, 0.073)
    end_2 = surface_point(0.872, 0.177)
    goto_pose(start_2, grip_q)
    for _ in range(2):
        goto_pose(end_2, grip_q)
        goto_pose(start_2, grip_q)
    start_3 = surface_point(-0.484, 0.161)
    end_3 = surface_point(1.0, 0.25)
    goto_pose(start_3, grip_q)
    for _ in range(2):
        goto_pose(end_3, grip_q)
        goto_pose(start_3, grip_q)
    goto_pose(start_3 + clearance * up, grip_q)

perform(roles)
