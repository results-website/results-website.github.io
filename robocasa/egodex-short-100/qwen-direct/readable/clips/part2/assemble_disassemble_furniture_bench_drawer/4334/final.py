from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.verify_fit('small white box', 'threaded neck on large white box', 'INSERT')
    left.grasp('large white box')
    right.grasp('small white box')
    right.slide_in_along('threaded neck on large white box')
    right.release()
    left.release()
