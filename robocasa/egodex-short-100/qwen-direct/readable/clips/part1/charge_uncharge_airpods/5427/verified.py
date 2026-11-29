from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left',))
    left = hands['left']

    left.grasp('airpods')
    left.lower_onto('white case')
    left.release()
