from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('white box', 'brown cardboard box', 'INSERT')
    right.grasp('white box')
    right.insert_into('brown cardboard box')
    right.lower_onto('brown cardboard box')
    right.release()
