from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('green die')
    right.lower_onto('blue plate')
    right.release()
