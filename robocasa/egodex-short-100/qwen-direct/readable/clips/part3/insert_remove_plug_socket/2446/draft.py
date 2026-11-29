from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()

    right.verify_fit('power cord', 'socket', 'INSERT')
    right.grasp('power cord')
    right.insert_into('socket')
    right.release()
