from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('white box')
    right.stand_long_axis_upright()
    right.lower_onto('brown cardboard box')
    right.release()
