from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('white block')
    right.lower_into('white tray')
    right.release()
