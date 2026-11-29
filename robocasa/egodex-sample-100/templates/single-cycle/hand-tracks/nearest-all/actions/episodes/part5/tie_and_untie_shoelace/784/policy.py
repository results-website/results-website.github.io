import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · person begins to tie shoelaces on a single shoe
    unresolved('other', 'shoe laces', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · person continues tying shoelaces on the shoe
    unresolved('other', 'shoe laces', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · person adjusts the position of the laces while tying
    unresolved('other', 'shoe laces', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · person finishes tying the shoelaces and lets go of the shoe
    unresolved('other', 'shoe laces', 'none', 'The named object has no unique matching mask track.')


perform()
