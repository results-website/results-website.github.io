import numpy as np
from scipy.spatial.transform import Rotation


def transfer():
    item = 'blue cup'
    source = 'table'
    destination = 'speaker case'

    # Frames 0–33 · reach
    label = f"{item} at the {source}"
    initial, _ = bounds(label)
    grasp, q = sample_grasp_pose(label)
    open_gripper()
    goto_pose(grasp, q, z_approach=0.0)

    # Frames 34–34 · grasp
    close_gripper()
    target = grasp.copy()
    goal_xy, support_z, rim_z = support_surface(destination, 'in')
    travel = goal_xy - initial[:2]
    distance = np.linalg.norm(travel)
    if distance < 0.001:
        raise RuntimeError("The target direction is unresolved.")
    side = np.array([-travel[1], travel[0]]) / distance
    _, half = bounds(item)
    tool_to_bottom = grasp[2] - (initial[2] - half[2])
    progress, lateral_m = 0.0, 0.0

    # Frames 34–46 · advance + sidestep + raise
    progress = 0.373
    lateral_m = 0.1218
    target[2] = grasp[2] + (0.1463)
    goto_pose(target.copy(), q)
    held, _ = bounds(item)
    if held[2] - initial[2] < 0.5 * 0.1463:
        raise RuntimeError("The object did not rise with the gripper.")
    target[:2] = grasp[:2] + progress * travel + lateral_m * side
    target[2] = max(target[2], rim_z + tool_to_bottom + 0.01)
    goto_pose(target.copy(), q)

    # Frames 46–53 · advance + sidestep + lower
    progress = 0.4669
    lateral_m = 0.1452
    target[2] = grasp[2] + (0.117)
    target[:2] = grasp[:2] + progress * travel + lateral_m * side
    target[2] = max(target[2], rim_z + tool_to_bottom + 0.01)
    goto_pose(target.copy(), q)

    # Frames 53–65 · advance + sidestep + raise
    progress = 0.74
    lateral_m = 0.0659
    target[2] = grasp[2] + (0.1881)
    target[:2] = grasp[:2] + progress * travel + lateral_m * side
    target[2] = max(target[2], rim_z + tool_to_bottom + 0.01)
    goto_pose(target.copy(), q)

    # Frames 65–78 · advance + sidestep + lower
    progress = 1.0
    lateral_m = 0.0
    target[2] = grasp[2] + (0.109)
    target[:2] = grasp[:2] + progress * travel + lateral_m * side
    target[2] = max(target[2], rim_z + tool_to_bottom + 0.01)
    goto_pose(target.copy(), q)

    # Frames 78–78 · release
    held, half = bounds(item)
    if np.linalg.norm(held[:2] - goal_xy) > 0.02:
        raise RuntimeError("The object did not reach the destination.")
    descent = held[2] - half[2] - (support_z + 0.01)
    if descent < 0:
        raise RuntimeError("The measured object is below the release target.")
    target[2] -= descent
    goto_pose(target.copy(), q)
    open_gripper()

    # Frames 79–84 · withdraw
    target[2] += 0.0365
    goto_pose(target.copy(), q)

    # Deployment check from the requested placement relation
    final, half = bounds(item)
    gap = final[2] - half[2] - support_z
    xy_error = np.linalg.norm(final[:2] - goal_xy)
    if xy_error > 0.02 or abs(gap) > 0.02 or final[2] - half[2] > rim_z + 0.01:
        raise RuntimeError("Fresh geometry does not support the requested placement.")
    return {"xy_error_m": float(xy_error), "bottom_above_support_m": float(gap)}


def bounds(label):
    center, q, lengths = get_object_pose(label, return_bbox_extent=True)
    center, lengths = np.asarray(center), np.asarray(lengths)
    if center.shape != (3,) or lengths.shape != (3,) or not np.isfinite([center, lengths]).all() or np.any(lengths < 0):
        raise ValueError(f"Invalid RGB-D bounds for {label}")
    axes = Rotation.from_quat(np.roll(q, -1)).as_matrix()
    return center, np.abs(axes) @ (lengths / 2)


def support_surface(destination, relation):
    """Request metric geometry from live RGB-D. All heights are in the robot world frame."""
    center, half = bounds(destination)
    label = ("inside floor of the " if relation == "in" else "flat upper surface of the ") + destination
    patch, size = bounds(label)
    if 2 * size[2] > 0.02 or np.any(np.abs(patch - center) > half + 0.01):
        raise RuntimeError("A thin support patch within the destination could not be localized.")
    z, rim = patch[2] + size[2], center[2] + half[2]
    if relation == "in" and z > rim:
        raise RuntimeError("The estimated floor is above the rim.")
    return patch[:2], z, rim


RESULT = transfer()
