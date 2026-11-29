from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('white block', 'slot on main structure', 'INSERT')
    right.grasp('white block')
    right.insert_into('slot on main structure')
    right.release()
