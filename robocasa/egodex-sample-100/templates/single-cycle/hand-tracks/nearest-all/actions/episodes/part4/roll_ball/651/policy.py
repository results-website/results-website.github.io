import numpy as np


def roll_toward(ball, goal):
    # Sweep from behind the free sphere toward the next measured endpoint.
    center, _, size = get_object_pose(ball, return_bbox_extent=True)
    delta = goal - center
    delta[2] = 0.
    travel = np.linalg.norm(delta)
    if travel < 0.005:
        return
    direction = delta / travel
    # Align the flat side of the fingers with the direction of the push.
    yaw = (np.arctan2(direction[1], direction[0]) % np.pi) - np.pi / 2
    wrist = np.array([0., np.cos(yaw / 2), np.sin(yaw / 2), 0.])
    approach = center - direction * (max(size[:2]) / 2 + 0.037)
    goto_pose(approach + [0, 0, 0.08], wrist)
    close_gripper()
    goto_pose(approach, wrist)
    follow_through = approach + direction * (0.037 + travel)
    goto_pose(follow_through, wrist)
    goto_pose(follow_through + [0, 0, 0.08], wrist)


def perform():
    object_ball_1 = 'nearest'

    # Phase 1 · right hand rolls ball toward center
    goal, _, _ = get_object_pose(object_ball_1, return_bbox_extent=True)
    left_push_out = np.array([-0.2136, -0.9769, 0.0])
    right_push_back = np.array([0.2136, 0.9769, 0.0])
    for outward_m, return_m in [(0.2243, 0.2451), (0.2558, 0.2611), (0.25, 0.2479), (0.2583, 0.2507), (0.2399, 0.1459)]:
        goal = goal + left_push_out * outward_m
        roll_toward(object_ball_1, goal)
        goal = goal + right_push_back * return_m
        roll_toward(object_ball_1, goal)


perform()
