from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('hand sanitizer bottle')
    right.lower_into('transparent plastic container')
    right.release()
