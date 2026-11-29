from readable_api import Hands, Landmark


def perform(robot):
    hands = Hands(robot, ('right',))
    right = hands['right']

    original_stack = Landmark(robot, 'green plate')

    placements = [
        ('green plate', 'right'),
        ('blue plate', 'left'),
        ('yellow plate', 'near'),
    ]
    for item, side in placements:
        right.grasp(item)
        right.lower_beside(original_stack, side=side)
        right.release()
