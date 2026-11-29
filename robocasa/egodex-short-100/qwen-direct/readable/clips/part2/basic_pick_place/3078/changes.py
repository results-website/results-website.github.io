from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('bread slice')
    if not right.fits_in_opening('blue bowl'):
        right.stand_long_axis_upright()
    right.lower_into('blue bowl')
    right.release()
