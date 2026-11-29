from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('white block', 'threaded neck on white block', 'INSERT')
    right.grasp('white block')
    right.insert_into('threaded neck on white block')
    right.release()
