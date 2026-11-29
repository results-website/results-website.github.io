from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('colorful cutlery')
    left.stand_long_axis_upright()
    left.lower_into('metal container')
    left.release()
