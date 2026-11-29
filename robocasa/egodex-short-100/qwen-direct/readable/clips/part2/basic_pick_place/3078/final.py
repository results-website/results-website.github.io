from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('yellow sponge')
    right.lower_into('blue bowl')
    right.release()
