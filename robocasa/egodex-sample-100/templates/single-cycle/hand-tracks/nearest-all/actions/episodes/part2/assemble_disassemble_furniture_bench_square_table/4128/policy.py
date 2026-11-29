import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · The left hand picks up a bottle cap and moves it towards the white structure on the green surface.
    unresolved('carry', 'bottle cap', 'none', 'The named object has no unique matching mask track.')


perform()
