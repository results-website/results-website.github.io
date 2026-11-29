from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('utensils')
    if not left.fits_in_opening('container'):
        left.stand_long_axis_upright()
    left.lower_into('container')
    left.release()
