from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('creamer')
    right.lower_onto('box')
    right.release()
