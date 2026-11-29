from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.verify_fit('plug', 'socket on power strip', 'INSERT')
    left.grasp('power strip')
    right.grasp('plug')
    right.insert_into('socket on power strip')
    right.release()
    left.release()
