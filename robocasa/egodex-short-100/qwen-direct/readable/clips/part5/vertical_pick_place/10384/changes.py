from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('hand sanitizer bottle')
    if not right.fits_in_opening('clear plastic container'):
        right.stand_long_axis_upright()
    right.lower_into('clear plastic container')
    right.release()
