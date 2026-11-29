import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_dominoes_1 = 'nearest'

    # Phase 1 · arranging dominoes on table
    unresolved('other', 'dominoes', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 2 · gathering dominoes together
    unresolved('other', 'dominoes', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · spreading dominoes out
    unresolved('other', 'dominoes', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · picking up dominoes
    unresolved('other', 'dominoes', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 5 · placing domino down
    unresolved('other', 'domino', 'none', 'The named object has no unique matching mask track.')


perform()
