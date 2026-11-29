from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('grapes')
    if not right.fits_in_opening('refrigerator door'):
        right.stand_long_axis_upright()
    right.lower_into('refrigerator door')
    right.release()
