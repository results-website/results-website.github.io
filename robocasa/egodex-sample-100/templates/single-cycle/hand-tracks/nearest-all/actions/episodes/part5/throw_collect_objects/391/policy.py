import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up the box from the table
    unresolved('carry', 'box', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · pulls out clothes from the box
    unresolved('carry', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · pulls out more clothes from the box
    unresolved('carry', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · puts the box on the table
    unresolved('carry', 'box', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · spreads the clothes on the table
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')


perform()
