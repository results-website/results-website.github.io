import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_t_shirt_1 = 'nearest'

    # Phase 1 · picks up the t-shirt from the bed
    unresolved('carry', 't-shirt', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · unfolds the t-shirt
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 3 · spreads out the t-shirt on the bed
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 4 · folds the t-shirt lengthwise
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 5 · folds the t-shirt widthwise
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')

    # Phase 6 · adjusts the folded t-shirt on the bed
    unresolved('other', 't-shirt', 'none', 'The proposed effect has no grounded execution primitive.')


perform()
