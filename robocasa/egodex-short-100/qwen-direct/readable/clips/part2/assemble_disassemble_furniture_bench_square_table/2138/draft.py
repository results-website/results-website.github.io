from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.verify_fit('white block', 'white base', 'EXTRACT')
    left.grasp('left hand stabilizes white block')
    right.grasp('white block')
    right.pull_out_of('white base')
    left.release()
