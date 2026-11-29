from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.verify_fit('white rectangular block', 'circular recess on the right side of the white base', 'INSERT')
    left.grasp('right side of the white base')
    right.grasp('white rectangular block')
    right.insert_into('circular recess on the right side of the white base')
    right.release()
    left.release()
