from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('red screwdriver')
    right.lower_onto('baking tray')
    right.release()
