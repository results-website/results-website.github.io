from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    left.grasp('pink block')
    left.lower_onto('green block')
    left.release()

    left.grasp('light green block')
    left.lower_onto('pink-green tower')
    left.release()

    right.grasp('white block')
    right.lower_onto('light green block')
    right.release()
