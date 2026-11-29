import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Both hands press down on the cube to open it.
    unresolved('operate_fixture', 'cube', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · The right hand picks up the top part of the cube and moves it away.
    unresolved('carry', 'cube', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · The right hand places the top part of the cube on the bed.
    unresolved('carry', 'cube', 'none', 'The named object has no unique matching mask track.')


perform()
