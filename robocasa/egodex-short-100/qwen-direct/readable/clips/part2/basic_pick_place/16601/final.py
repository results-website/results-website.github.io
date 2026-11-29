from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('yellow toy fruit')
    right.lower_into('yellow bowl')
    right.release()
