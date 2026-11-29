import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Both hands reach towards the Lego block, left hand grasps the red piece on top.
    unresolved('other', 'Lego block', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Left hand detaches the red piece from the blue base and places it to the left side.
    unresolved('other', 'Lego piece', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Right hand holds the blue base while left hand picks up the yellow piece attached to it.
    unresolved('other', 'Lego block', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · Both hands place the detached pieces (red and yellow) next to each other on the bedsheet, then release them.
    unresolved('other', 'Lego pieces', 'none', 'The named object has no unique matching mask track.')


perform()
