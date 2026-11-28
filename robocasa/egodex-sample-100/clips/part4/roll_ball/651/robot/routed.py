import numpy as np
from scipy.spatial.transform import Rotation

DOWN = np.array([0., 1., 0., 0.])

def perform():
    target = 'red ball'
    # Source frames 15–33
    roll_across(goto_pose_arm0, target, 'work surface', (-0.259, -0.9659), 0.1113)
    # Source frames 33–66
    roll_across(goto_pose_arm1, target, 'work surface', (0.2228, 0.9749), 0.2101)
    # Source frames 66–87
    roll_across(goto_pose_arm0, target, 'work surface', (-0.2488, -0.9686), 0.1878)
    # Source frames 87–111
    roll_across(goto_pose_arm1, target, 'work surface', (0.2714, 0.9625), 0.107)
    # Source frames 132–159
    roll_across(goto_pose_arm0, target, 'work surface', (-0.1812, -0.9834), 0.173)
    # Source frames 159–183
    roll_across(goto_pose_arm1, target, 'work surface', (0.2026, 0.9793), 0.1931)
    # Source frames 198–219
    roll_across(goto_pose_arm0, target, 'work surface', (-0.2221, -0.975), 0.1585)
    # Source frames 219–240
    roll_across(goto_pose_arm1, target, 'work surface', (0.189, 0.982), 0.1431)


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
