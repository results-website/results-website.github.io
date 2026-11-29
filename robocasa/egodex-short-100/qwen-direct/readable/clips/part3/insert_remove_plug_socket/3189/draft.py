from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('power strip plug', 'power strip socket', 'INSERT')
    right.grasp('power strip plug')
    right.insert_into('power strip socket')
    right.lower_into('power strip')
    right.release()
