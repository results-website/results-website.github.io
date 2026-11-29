import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Hand picks up the plate with fruits on it.
    unresolved('carry', 'plate', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Hand carries the melon from the plate to the basket.
    unresolved('carry', 'melon', 'basket', 'The named object has no unique matching mask track.')

    # Phase 3 · Hand carries the plate away from the basket.
    unresolved('carry', 'plate', 'none', 'The named object has no unique matching mask track.')


perform()
