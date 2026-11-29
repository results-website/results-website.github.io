from readable_api import Hands, Surface


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('cloth')
    surface = Surface(robot, 'phone')
    start = surface.region('middle right')
    left.touch_surface(surface, start)
    passes = [
        ('right edge', 6),
        ('near edge', 9),
        ('far edge', 9),
        ('near left corner', 13),
    ]
    scale = surface.fit_passes(start, passes)
    for edge, distance_cm in passes:
        left.wipe_toward(surface, edge, distance_cm=distance_cm * scale)
    left.return_to_pickup_spot()
    left.release()
