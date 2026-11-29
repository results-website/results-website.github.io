from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    left.grasp('cup')
    right.grasp('bottle')
    right.position_mouth_over('cup')
    right.tilt_toward('cup', degrees=70)
    right.return_to_upright()
    right.return_to_pickup_spot()
    right.release()
    left.release()
