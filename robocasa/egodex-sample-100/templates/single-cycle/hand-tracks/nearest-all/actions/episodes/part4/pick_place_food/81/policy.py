import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Hand picks up cherry tomato from plate.
    unresolved('carry', 'cherry tomato', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Hand carries cherry tomato to basket and places it inside.
    unresolved('carry', 'cherry tomato', 'basket', 'The named object has no unique matching mask track.')

    # Phase 3 · Hand moves away from basket and remains idle.
    unresolved('other', 'none', 'none', 'The named object has no unique matching mask track.')


perform()
