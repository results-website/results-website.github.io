from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('grapes')
    right.lower_into('refrigerator door')
    right.release()
