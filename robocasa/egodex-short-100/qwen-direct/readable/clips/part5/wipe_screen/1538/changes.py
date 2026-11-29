from readable_api import Hands, Surface


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('wipe')
    surface = Surface(robot, 'phone')
    start = surface.point(from_left=0, from_near=0)
    right.touch_surface(surface, start)
    turning_regions = [
        surface.point(from_left=0.9, from_near=0.6),
        surface.point(from_left=0.4, from_near=0.2),
        surface.point(from_left=0.7, from_near=0.3),
    ]
    for region in turning_regions:
        right.wipe_to(region)
