import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · Hand picks up the red plate and moves it to the left.
    unresolved('carry', 'red plate', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · Hand picks up the yellow plate and moves it to the left.
    unresolved('carry', 'yellow plate', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · Hand picks up the green plate and moves it to the left.
    unresolved('carry', 'green plate', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · Hand picks up the blue plate and moves it to the left.
    unresolved('carry', 'blue plate', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · Hand stacks all the plates on top of each other.
    unresolved('stack', 'stack of plates', 'none', 'The named object has no unique matching mask track.')


perform()
