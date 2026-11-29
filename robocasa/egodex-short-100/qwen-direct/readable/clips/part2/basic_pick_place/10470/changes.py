from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('pink plush toy')
    if not right.fits_in_opening('purple plastic scoop'):
        right.stand_long_axis_upright()
    right.lower_into('purple plastic scoop')
    right.release()
