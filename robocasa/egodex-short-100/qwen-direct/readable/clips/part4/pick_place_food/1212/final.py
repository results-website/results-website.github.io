from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('donut')
    right.lower_onto('plate')
    right.release()
