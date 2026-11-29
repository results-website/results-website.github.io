import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · hands move toward the paper towel holder
    unresolved('other', 'paper towel holder', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · hands hold and rotate the paper towel holder
    unresolved('other', 'paper towel holder', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · right hand pulls out a piece of paper towel
    unresolved('other', 'paper towel', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · hands let go of the paper towel and spread fingers apart
    unresolved('other', 'paper towel', 'none', 'The named object has no unique matching mask track.')


perform()
