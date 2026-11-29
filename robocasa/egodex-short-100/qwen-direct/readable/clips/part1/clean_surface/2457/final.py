from readable_api import Hands, Surface


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.remember_resting_spot('cloth', support='tabletop support surface')
    left.require_holding('cloth')
    surface = Surface(robot, 'surface')
    start = surface.region('near center')
    left.touch_surface(surface, start)
    passes = [
        ('near right corner', 21),
        ('far edge', 17),
        ('near edge', 20),
        ('far edge', 20),
        ('near edge', 20),
        ('far edge', 19),
        ('near edge', 19),
        ('far edge', 22),
        ('near edge', 21),
        ('far left corner', 31),
    ]
    for edge, distance_cm in passes:
        left.wipe_toward(surface, edge, distance_cm=distance_cm)
    left.return_to_pickup_spot()
    left.release()
