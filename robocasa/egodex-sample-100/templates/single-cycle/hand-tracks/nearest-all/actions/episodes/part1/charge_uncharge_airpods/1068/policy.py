import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up earbud with right hand, holds it with left hand
    unresolved('other', 'earbud', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · holds earbud with both hands
    unresolved('other', 'earbud', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · places earbud on bed with right hand
    unresolved('other', 'earbud', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · picks up earbud with right hand, holds it with left hand
    unresolved('other', 'earbud', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · holds earbud with both hands
    unresolved('other', 'earbud', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · places earbud on bed with right hand
    unresolved('other', 'earbud', 'none', 'The named object has no unique matching mask track.')


perform()
