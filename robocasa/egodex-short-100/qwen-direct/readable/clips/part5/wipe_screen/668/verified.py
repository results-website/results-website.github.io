from readable_api import Hands, Surface


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    left.grasp('phone')
    right.grasp('cloth')
    surface = Surface(robot, 'phone')
    start = surface.point(from_left=0.4, from_near=0.6)
    right.touch_surface(surface, start)
    turning_regions = [
        surface.point(from_left=0.4, from_near=0.8),
        surface.point(from_left=1, from_near=0),
    ]
    for region in turning_regions:
        right.wipe_to(region)
    right.lower_beside('phone', side='right')
    right.release()
    left.release()
