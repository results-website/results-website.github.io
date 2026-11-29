from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('screwdriver')
    right.lower_onto('tray')
    right.release()
