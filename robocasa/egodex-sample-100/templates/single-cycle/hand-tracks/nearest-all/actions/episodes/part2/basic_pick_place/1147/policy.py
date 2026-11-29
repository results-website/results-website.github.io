import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · right hand picks up the green cone from the table
    unresolved('carry', 'green cone', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · right hand carries the green cone to the yellow bowl and places it inside
    unresolved('other', 'green cone', 'yellow bowl', 'The named object has no unique matching mask track.')


perform()
