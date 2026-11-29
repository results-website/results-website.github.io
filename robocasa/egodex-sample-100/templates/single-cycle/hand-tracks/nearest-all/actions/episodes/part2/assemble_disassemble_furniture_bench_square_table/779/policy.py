import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · picks up a small white cube from the floor
    unresolved('carry', 'cube', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · places the cube onto the puzzle base
    unresolved('carry', 'cube', 'puzzle base', 'The named object has no unique matching mask track.')


perform()
