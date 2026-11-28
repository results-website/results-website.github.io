import numpy as np
from scipy.spatial.transform import Rotation

DOWN = np.array([0., 1., 0., 0.])

def perform():
    target = 'red ball'
    # Source frames 9–30
    roll_across(target, 'work surface', (-0.2736, -0.9618), 0.1239)
    # Source frames 69–93
    roll_across(target, 'work surface', (-0.1673, -0.9859), 0.1405)
    # Source frames 93–102
    roll_across(target, 'work surface', (0.1371, 0.9906), 0.108)
    # Source frames 126–147
    roll_across(target, 'work surface', (-0.136, -0.9907), 0.1635)
    # Source frames 147–177
    roll_across(target, 'work surface', (0.3242, 0.946), 0.2143)
    # Source frames 186–201
    roll_across(target, 'work surface', (-0.2879, -0.9577), 0.1612)
    # Source frames 240–258
    roll_across(target, 'work surface', (-0.0656, -0.9978), 0.1757)
    # Source frames 258–288
    roll_across(target, 'work surface', (0.0297, 0.9996), 0.2018)
    # Source frames 288–297
    roll_across(target, 'work surface', (0.081, -0.9967), 0.0519)


def task_frame(label):
    center, quat, extent = get_object_pose(label, return_bbox_extent=True)
    axes = Rotation.from_quat(np.roll(quat, -1)).as_matrix()
    return np.asarray(center), axes, np.asarray(extent)


def roll_across(ball, surface, heading, demonstrated_distance):
    _, axes, _ = task_frame(surface)
    start, _, size = task_frame(ball)
    direction = axes[:, :2] @ np.asarray(heading)
    direction /= np.linalg.norm(direction)
    radius = float(np.mean(size) / 2)
    # The installed rounded pusher has a 12 mm radius.
    behind = start - direction * (radius + .012 + .008)
    up = axes[:, 2]
    goto_pose(behind + .075 * up, DOWN)
    goto_pose(behind, DOWN)
    travel = min(demonstrated_distance, .18)
    end = start + direction * travel
    goto_pose(end, DOWN)
    goto_pose(end + .075 * up, DOWN)
    after, _, _ = task_frame(ball)
    if np.dot(after - start, direction) < .025:
        raise RuntimeError("Ball motion could not be verified.")


perform()
