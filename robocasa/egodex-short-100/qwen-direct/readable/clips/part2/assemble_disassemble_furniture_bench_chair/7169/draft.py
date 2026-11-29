from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('white cube', 'slot on white structure', 'INSERT')
    right.grasp('white cube')
    right.insert_into('slot on white structure')
    right.release()
