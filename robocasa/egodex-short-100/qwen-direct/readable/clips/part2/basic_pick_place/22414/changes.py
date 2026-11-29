from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('yellow die')
    if not right.fits_in_opening('tub'):
        right.stand_long_axis_upright()
    right.lower_into('tub')
    right.release()
