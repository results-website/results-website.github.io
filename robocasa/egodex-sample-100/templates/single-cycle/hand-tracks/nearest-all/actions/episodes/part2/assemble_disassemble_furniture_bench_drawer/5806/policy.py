import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_box_1 = 'nearest'

    # Phase 1 · person picks up a small white box
    unresolved('other', 'box', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · person stacks two boxes on top of each other
    unresolved('other', 'box', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
