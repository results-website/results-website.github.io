import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up green block
    unresolved('carry', 'green block', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · holds green block
    unresolved('other', 'green block', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · places green block on white block
    unresolved('carry', 'green block', 'white block', 'The named object has no unique matching mask track.')

    # Phase 4 · places yellow block on blue block
    unresolved('carry', 'yellow block', 'blue block', 'The named object has no unique matching mask track.')

    # Phase 5 · picks up blue block
    unresolved('carry', 'blue block', 'none', 'The named object has no unique matching mask track.')

    # Phase 6 · places blue block on top of other blocks
    unresolved('carry', 'blue block', 'none', 'The named object has no unique matching mask track.')


perform()
