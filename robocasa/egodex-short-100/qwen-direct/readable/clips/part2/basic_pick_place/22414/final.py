from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('yellow die')
    right.lower_into('gray tray')
    right.release()
