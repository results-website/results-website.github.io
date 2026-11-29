from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('yellow toy fruit', 'yellow bowl', 'INSERT')
    right.grasp('yellow toy fruit')
    right.insert_into('yellow bowl')
    right.lower_into('yellow bowl')
    right.release()
