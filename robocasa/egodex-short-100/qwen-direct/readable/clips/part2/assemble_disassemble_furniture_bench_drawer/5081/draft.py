from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('drawer', 'white box', 'PULL_DRAWER')
    right.grasp('drawer')
    right.slide_out_along('white box')
    right.lower_onto('red bedspread')
    right.release()

    right.grasp('drawer')
    right.lower_onto('red bedspread')
    right.release()
