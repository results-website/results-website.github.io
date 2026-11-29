import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():
    object_banana_1 = 'nearest'

    # Phase 1 · picks up cup and moves it to the left side of the red cloth
    unresolved('carry', 'cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · picks up banana and moves it to the left side of the red cloth
    unresolved('carry', 'banana', 'none', 'No sustained hand proximity with a usable pose track in the proposed window.')

    # Phase 3 · picks up plate and moves it to the left side of the red cloth
    unresolved('carry', 'plate', 'none', 'Distinct proposed object names resolve to one mask. The object switch needs separate tracks.')

    # Phase 4 · picks up fork and moves it to the left side of the red cloth
    unresolved('carry', 'fork', 'none', 'Distinct proposed object names resolve to one mask. The object switch needs separate tracks.')

    # Phase 5 · folds the red cloth in half
    unresolved('other', 'red cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · folds the red cloth again and smooths it out
    unresolved('other', 'red cloth', 'none', 'The named object has no unique matching mask track.')


perform()
