from readable_api import Hands, Surface


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('cloth')
    surface = Surface(robot, 'phone')
    start = surface.region('middle left')
    left.touch_surface(surface, start)
    passes = [
        ('far right corner', 4),
        ('near edge', 11),
        ('far right corner', 7),
        ('near right corner', 2),
        ('far left corner', 9),
    ]
    scale = surface.fit_passes(start, passes)
    for edge, distance_cm in passes:
        left.wipe_toward(surface, edge, distance_cm=distance_cm * scale)
    left.return_to_pickup_spot()
    left.release()
