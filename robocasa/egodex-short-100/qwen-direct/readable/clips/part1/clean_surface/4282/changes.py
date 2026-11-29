from readable_api import Hands, Surface


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.remember_resting_spot('cloth', support='tabletop support surface')
    left.require_holding('cloth')
    surface = Surface(robot, 'table')
    start = surface.region('middle left')
    left.touch_surface(surface, start)
    passes = [
        ('right edge', 5),
        ('far left corner', 2),
        ('near right corner', 4),
        ('far left corner', 4),
        ('near right corner', 4),
        ('left edge', 10),
        ('near right corner', 8),
        ('left edge', 3),
    ]
    scale = surface.fit_passes(start, passes)
    for edge, distance_cm in passes:
        left.wipe_toward(surface, edge, distance_cm=distance_cm * scale)
    left.return_to_pickup_spot()
    left.release()
