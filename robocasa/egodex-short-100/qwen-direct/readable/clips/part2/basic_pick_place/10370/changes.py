from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('purple block')
    right.lower_beside('bowl', side='near')
    right.release()
