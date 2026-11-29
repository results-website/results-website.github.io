import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_slime_1 = 'nearest'

    # Phase 1 · picks up slime from table
    unresolved('carry', 'slime', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 2 · rolls slime between palms
    unresolved('roll', 'slime', 'none', 'A change in ball direction lacks an unambiguous near hand at departure.')
    raise RuntimeError('Video proposal is incomplete or malformed')


perform()
