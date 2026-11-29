from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('green book', 'white bookshelf', 'EXTRACT')
    right.grasp('green book')
    right.pull_out_of('white bookshelf')
    right.lower_onto('red book')
    right.release()
