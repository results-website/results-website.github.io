from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('hamburger')
    if not left.fits_in_opening('basket'):
        left.stand_long_axis_upright()
    left.lower_into('basket')
    left.release()
