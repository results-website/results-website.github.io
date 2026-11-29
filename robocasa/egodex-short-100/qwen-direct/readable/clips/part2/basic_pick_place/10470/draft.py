from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('pink toy')
    right.lower_into('purple scoop')
    right.release()
