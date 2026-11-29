from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.verify_fit('coca-cola bottle cap', 'threaded neck of coca-cola bottle', 'UNSCREW')
    left.grasp('coca-cola bottle')
    right.grasp('coca-cola bottle cap')
    right.unscrew_from('threaded neck of coca-cola bottle')
    right.lower_beside('coca-cola bottle', side='right')
    right.release()
    left.release()
