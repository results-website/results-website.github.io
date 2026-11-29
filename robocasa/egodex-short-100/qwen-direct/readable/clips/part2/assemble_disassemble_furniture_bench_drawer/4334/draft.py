from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('small white box', 'large white box', 'INSERT')
    right.grasp('small white box')
    right.insert_into('large white box')
    right.lower_into('large white box')
    right.release()
