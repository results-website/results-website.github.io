import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Hand moves toward the rubber duck and hovers over it.
    unresolved('other', 'rubber duck', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Hand picks up the rubber duck and places it into the dustpan.
    unresolved('use_tool', 'rubber duck', 'dustpan', 'The named object has no unique matching mask track.')


perform()
