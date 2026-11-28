import numpy as np
from scipy.spatial.transform import Rotation

DOWN = np.array([0., 1., 0., 0.])

def perform():
    target = 'red ball'
    # Source frames 0–33
    roll_across(goto_pose_arm0, target, 'work surface', (0.0328, -0.9995), 0.09)
    # Source frames 33–48
    roll_across(goto_pose_arm1, target, 'work surface', (-0.1079, 0.9942), 0.0869)
    # Source frames 63–87
    roll_across(goto_pose_arm0, target, 'work surface', (0.1285, -0.9917), 0.1368)
    # Source frames 87–102
    roll_across(goto_pose_arm1, target, 'work surface', (-0.1355, 0.9908), 0.1283)
    # Source frames 123–144
    roll_across(goto_pose_arm0, target, 'work surface', (0.2071, -0.9783), 0.0936)
    # Source frames 144–159
    roll_across(goto_pose_arm1, target, 'work surface', (-0.0359, 0.9994), 0.0943)
    # Source frames 174–195
    roll_across(goto_pose_arm0, target, 'work surface', (0.0896, -0.996), 0.1157)
    # Source frames 195–213
    roll_across(goto_pose_arm1, target, 'work surface', (-0.1151, 0.9933), 0.1358)
    # Source frames 258–273
    roll_across(goto_pose_arm1, target, 'work surface', (0.1525, 0.9883), 0.0485)
    # Source frames 273–297
    roll_across(goto_pose_arm0, target, 'work surface', (0.3048, -0.9524), 0.08)


def task_frame(label):
    center, quat, extent = get_object_pose(label, return_bbox_extent=True)
    axes = Rotation.from_quat(np.roll(quat, -1)).as_matrix()
    return np.asarray(center), axes, np.asarray(extent)


def roll_across(move, ball, surface, heading, demonstrated_distance):
    _, axes, _ = task_frame(surface)
    start, _, size = task_frame(ball)
    direction = axes[:, :2] @ np.asarray(heading)
    direction /= np.linalg.norm(direction)
    radius = float(np.mean(size) / 2)
    # The installed rounded pusher has a 12 mm radius.
    behind = start - direction * (radius + .012 + .008)
    up = axes[:, 2]
    move(behind + .075 * up, DOWN)
    move(behind, DOWN)
    travel = min(demonstrated_distance, .18)
    end = start + direction * travel
    move(end, DOWN)
    move(end + .075 * up, DOWN)
    after, _, _ = task_frame(ball)
    if np.dot(after - start, direction) < .025:
        raise RuntimeError("Ball motion could not be verified.")


perform()
