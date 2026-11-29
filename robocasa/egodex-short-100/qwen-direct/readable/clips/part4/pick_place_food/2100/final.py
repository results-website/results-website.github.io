from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('hamburger')
    left.lower_into('basket')
    left.release()
