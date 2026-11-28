import numpy as np
from scipy.spatial.transform import Rotation


def transfer():
    item = 'orange triangle block'
    source = 'dark blue bowl'
    destination = 'container lid'
    lift_m = 0.0748  # estimated wrist rise in the human demo
    margin_m = 0.01

    # CaP-X samples the grasp from the current RGB-D observation.
    pick_label = f"{item} at the {source}"
    start, _ = bounds(pick_label)
    grasp, q = sample_grasp_pose(pick_label)
    open_gripper()
    goto_pose(grasp, q, z_approach=0.05)
    close_gripper()
    lifted = grasp + [0, 0, lift_m]
    goto_pose(lifted, q)

    held, half = bounds(item)
    if held[2] - start[2] < 0.5 * lift_m:
        raise RuntimeError("The measured object did not rise enough.")

    # Keep the grasp orientation and compensate for an off-center grasp.
    goal, goal_half = bounds(destination)
    support, support_half = bounds('inside floor of the container lid')
    support_z = support[2] + support_half[2]
    rim_z = goal[2] + goal_half[2]
    if (2 * support_half[2] > 0.02
            or np.any(np.abs(support[:2] - goal[:2]) > goal_half[:2])
            or abs(support[2] - goal[2]) > goal_half[2] + margin_m):
        raise RuntimeError("The supporting surface could not be localized.")
    if support_z > rim_z:
        raise RuntimeError("The detected floor is above the rim.")
    carry = lifted.copy()
    carry[2] += max(0, rim_z + margin_m - (held[2] - half[2]))
    if carry[2] > lifted[2]:
        goto_pose(carry, q)
    carry[:2] += support[:2] - held[:2]
    goto_pose(carry, q)

    over, half = bounds(item)
    if np.linalg.norm(over[:2] - support[:2]) > 0.02:
        raise RuntimeError("The object did not reach the destination.")
    descent = over[2] - half[2] - (support_z + margin_m)
    if descent < 0:
        raise RuntimeError("The measured object is below the release target.")
    release = carry - [0, 0, descent]
    goto_pose(release, q)
    open_gripper()
    goto_pose(release + [0, 0, lift_m], q)

    final, half = bounds(item)
    bottom = final[2] - half[2]
    xy_error = np.linalg.norm(final[:2] - support[:2])
    if xy_error > 0.02 or abs(bottom - support_z) > 0.02 or bottom > rim_z + margin_m:
        raise RuntimeError("Final geometry does not support the requested placement.")
    return {"xy_error_m": float(xy_error), "bottom_above_support_m": float(bottom - support_z)}


def bounds(label):
    """Convert CaP-X's oriented box (full side lengths) to world-axis half-extents."""
    center, box_q, lengths = get_object_pose(label, return_bbox_extent=True)
    center, lengths = np.asarray(center, dtype=float), np.asarray(lengths, dtype=float)
    if not np.all(np.isfinite(center)) or not np.all(np.isfinite(lengths)) or np.any(lengths < 0):
        raise ValueError(f"Invalid bounding box for {label}")
    axes = Rotation.from_quat(np.roll(box_q, -1)).as_matrix()
    return center, np.abs(axes) @ (lengths / 2)


RESULT = transfer()
