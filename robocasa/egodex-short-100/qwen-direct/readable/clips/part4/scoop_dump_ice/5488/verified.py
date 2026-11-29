from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.grasp('purple scoop')
    right.lower_onto('tray')
    right.release()

    left.grasp('yellow cup')
    left.lower_onto('tray')
    left.release()

    left.grasp('ice')
    left.lower_beside('yellow cup', side='near')
    left.release()
