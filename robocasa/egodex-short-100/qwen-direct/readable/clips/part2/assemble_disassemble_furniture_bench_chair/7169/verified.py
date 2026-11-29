from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.verify_fit('white cube', 'top rail of white structure', 'INSERT')
    left.grasp('white structure')
    right.grasp('white cube')
    right.insert_into('top rail of white structure')
    right.release()
    left.release()
