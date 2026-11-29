from readable_api import Hands


def perform(robot):
    hands = Hands(robot, ('left', 'right'))
    left = hands['left']
    right = hands['right']

    left.grasp('cup')
    left.lift_by(height_cm=4)
    right.grasp('bottle')
    right.position_mouth_over('cup')
    right.tilt_toward('cup', degrees=60)
    right.return_to_upright()
    left.return_to_pickup_spot()
    left.release()
