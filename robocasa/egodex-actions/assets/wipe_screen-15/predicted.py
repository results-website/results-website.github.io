import numpy as np
from scipy.spatial.transform import Rotation

DOWN = np.array([0., 1., 0., 0.])

def perform():
    target = 'phone screen'
    # Source frames 118–196
    wipe_back_and_forth(target, strokes=3, first_sign=-1, span=0.1058, start_lane=-0.078, end_lane=-0.0857)
    # Source frames 214–287
    wipe_back_and_forth(target, strokes=4, first_sign=-1, span=0.1496, start_lane=0.0, end_lane=0.0724)


def task_frame(label):
    center, quat, extent = get_object_pose(label, return_bbox_extent=True)
    axes = Rotation.from_quat(np.roll(quat, -1)).as_matrix()
    return np.asarray(center), axes, np.asarray(extent)


def wipe_back_and_forth(surface, strokes, first_sign, span, start_lane, end_lane):
    center, axes, extent = task_frame(surface)
    top = center + axes[:, 2] * (extent[2] / 2)
    # The tool center point is the bottom of the attached pad.
    # Clamp the source stroke to leave the pad on the target and use 2 mm compliance.
    half_span = min(span / 2, max(0., extent[0] / 2 - .014))
    lane_limit = max(0., extent[1] / 2 - .018)
    def point(sign, lane, height):
        return (top + axes[:, 0] * (sign * half_span)
                + axes[:, 1] * np.clip(lane, -lane_limit, lane_limit)
                + axes[:, 2] * height)
    sign = -first_sign
    goto_pose(point(sign, start_lane, .045), DOWN)
    goto_pose(point(sign, start_lane, -.002), DOWN)
    lane = start_lane
    for index in range(strokes):
        sign = -sign
        lane = start_lane + (end_lane - start_lane) * (index + 1) / strokes
        goto_pose(point(sign, lane, -.002), DOWN)
    goto_pose(point(sign, lane, .045), DOWN)


perform()
