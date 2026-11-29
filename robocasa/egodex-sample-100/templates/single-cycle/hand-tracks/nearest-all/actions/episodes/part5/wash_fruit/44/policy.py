import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · washing olives under running water
    unresolved('other', 'olives', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · placing washed olives into a white bowl
    unresolved('carry', 'olives', 'bowl', 'The named object has no unique matching mask track.')

    # Phase 3 · picking an apple from a basket
    unresolved('carry', 'apple', 'basket', 'The named object has no unique matching mask track.')


perform()
