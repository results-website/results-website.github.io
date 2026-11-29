import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Hand picks up blue plate and places it on the bed.
    unresolved('carry', 'plate', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Hand picks up green plate and places it on the bed.
    unresolved('carry', 'plate', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Hand picks up red plate and places it on the bed.
    unresolved('carry', 'plate', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · Hand picks up yellow plate and places it on the bed.
    unresolved('carry', 'plate', 'none', 'The named object has no unique matching mask track.')


perform()
