from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    left.verify_fit('lego brick', 'top studs of green lego brick', 'INSERT')
    left.grasp('lego brick')
    left.insert_into('top studs of green lego brick')
    left.lower_onto('stack')
    left.release()

    right.verify_fit('lego brick', 'top studs of green lego brick', 'INSERT')
    right.grasp('lego brick')
    right.insert_into('top studs of green lego brick')
    right.lower_onto('stack')
    right.release()
