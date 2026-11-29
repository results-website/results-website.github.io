import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Both hands adjust position of white block structure on green surface.
    unresolved('other', 'blocks', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Right hand gently taps and adjusts the right side of the block structure.
    unresolved('other', 'blocks', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Right hand lifts and carries away the rightmost stack of blocks.
    unresolved('carry', 'blocks', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · Right hand rests flat on the green surface after carrying away the blocks.
    unresolved('other', 'none', 'none', 'The named object has no unique matching mask track.')


perform()
