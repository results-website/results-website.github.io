from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('purell bottle')
    if not right.fits_in_opening('transparent plastic container'):
        right.stand_long_axis_upright()
    right.lower_into('transparent plastic container')
    right.release()
