import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Both hands move toward objects on bed.
    unresolved('carry', 'cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Right hand picks up the cup.
    unresolved('carry', 'cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Cup is rotated to show its features.
    unresolved('turn', 'cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · Cup is placed upright on the base.
    unresolved('carry', 'cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · Hands rest beside the placed cup.
    unresolved('other', 'cup', 'none', 'The named object has no unique matching mask track.')


perform()
