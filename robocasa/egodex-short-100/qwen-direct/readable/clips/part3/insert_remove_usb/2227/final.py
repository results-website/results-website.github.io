from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    left.verify_fit('rigid connector of white usb cable', 'usb port on black power strip', 'EXTRACT')
    right.grasp('black power strip')
    left.grasp('rigid connector of white usb cable')
    left.pull_out_of('usb port on black power strip')
    left.lower_beside('black power strip', side='right')
    left.release()
    right.release()
