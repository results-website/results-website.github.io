from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('hamburger')
    right.lower_into('basket')
    right.release()
