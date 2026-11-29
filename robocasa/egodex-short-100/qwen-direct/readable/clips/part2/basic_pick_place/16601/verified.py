from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('brown egg')
    if not right.fits_in_opening('yellow bowl'):
        right.stand_long_axis_upright()
    right.lower_into('yellow bowl')
    right.release()
