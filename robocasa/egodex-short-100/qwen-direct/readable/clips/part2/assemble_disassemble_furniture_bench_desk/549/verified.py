from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('white block')
    left.lower_onto('white plastic base')
    left.release()
