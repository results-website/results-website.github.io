import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up a wooden block from the box
    unresolved('carry', 'wooden block', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · places the wooden block on top of another wooden block
    unresolved('carry', 'wooden block', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · picks up a wooden block from the box
    unresolved('carry', 'wooden block', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · places the wooden block on top of another wooden block
    unresolved('carry', 'wooden block', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · picks up a wooden block from the box
    unresolved('carry', 'wooden block', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · places the wooden block on top of another wooden block
    unresolved('carry', 'wooden block', 'none', 'The named object has no unique matching mask track.')

    # Phase 7 · picks up a wooden block from the box
    unresolved('carry', 'wooden block', 'none', 'The named object has no unique matching mask track.')

    # Phase 8 · places the wooden block on top of another wooden block
    unresolved('carry', 'wooden block', 'none', 'The named object has no unique matching mask track.')


perform()
