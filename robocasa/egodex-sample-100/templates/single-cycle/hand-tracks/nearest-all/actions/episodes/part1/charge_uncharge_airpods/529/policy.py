import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up case
    unresolved('carry', 'case', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · holds case
    unresolved('carry', 'case', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · puts down case
    unresolved('carry', 'case', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · taps case
    unresolved('other', 'case', 'none', 'The named object has no unique matching mask track.')


perform()
