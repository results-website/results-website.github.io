from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('yellow duck')
    if not right.fits_in_opening('white dustpan'):
        right.stand_long_axis_upright()
    right.lower_into('white dustpan')
    right.release()
