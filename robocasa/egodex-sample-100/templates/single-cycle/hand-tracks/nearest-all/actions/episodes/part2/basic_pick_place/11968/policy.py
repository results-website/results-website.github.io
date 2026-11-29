import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_toy_orange_1 = 'proposed-1'

    # Phase 1 · right hand moves toy orange slightly to the left
    unresolved('other', 'toy orange', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · right hand picks up toy banana and turns it over
    unresolved('other', 'toy banana', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · right hand uses toy banana to scoop something into the bowl
    unresolved('use_tool', 'toy banana', 'bowl', 'No preceding acquisition establishes this hold.')


perform()
