from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    right.verify_fit('spine of book', 'right compartment of white corner shelf', 'EXTRACT')
    left.grasp('table near red book')
    right.grasp('spine of book')
    right.pull_out_of('right compartment of white corner shelf')
    right.lower_onto('red book')
    right.release()
    left.release()
