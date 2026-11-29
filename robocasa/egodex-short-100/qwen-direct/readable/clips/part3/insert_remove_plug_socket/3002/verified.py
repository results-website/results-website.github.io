from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('plug', 'socket on power strip', 'EXTRACT')
    right.grasp('plug')
    right.pull_out_of('socket on power strip')
