from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('colorful spoons')
    left.lower_into('metal container')
    left.release()
