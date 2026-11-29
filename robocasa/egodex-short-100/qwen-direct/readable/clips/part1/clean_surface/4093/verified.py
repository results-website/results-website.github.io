from readable_api import Hands, Surface


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.remember_resting_spot('lint roller', support='tabletop support surface')
    right.require_holding('lint roller')
    surface = Surface(robot, 'shirt')
    start = surface.region('middle right')
    right.touch_surface(surface, start)
    right.roll_toward(surface, 'near edge', distance_cm=7)
    right.return_to_pickup_spot()
    right.release()
