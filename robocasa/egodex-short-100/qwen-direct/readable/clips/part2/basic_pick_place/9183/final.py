from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('rubber duck')
    right.lower_into('white dustpan')
    right.release()
