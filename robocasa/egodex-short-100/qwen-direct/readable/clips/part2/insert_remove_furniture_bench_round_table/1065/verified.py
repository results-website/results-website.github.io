from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.verify_fit('white cross-shaped object', 'threaded neck on white circular base', 'UNSCREW')
    left.grasp('white circular base')
    right.grasp('white cross-shaped object')
    right.unscrew_from('threaded neck on white circular base')
    right.lower_beside('white circular base', side='right')
    right.release()
    left.release()
