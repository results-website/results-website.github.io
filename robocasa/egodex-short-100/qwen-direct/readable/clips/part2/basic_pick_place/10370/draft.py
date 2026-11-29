from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('purple block')
    right.lower_into('bowl')
    right.release()
