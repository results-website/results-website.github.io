from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.grasp('small white cube')
    right.stand_long_axis_upright()
    right.lower_onto("chair's right leg")
    right.release()
