from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('power strip plug', 'socket on power strip', 'INSERT')
    right.grasp('power strip plug')
    right.insert_into('socket on power strip')
    right.release()
