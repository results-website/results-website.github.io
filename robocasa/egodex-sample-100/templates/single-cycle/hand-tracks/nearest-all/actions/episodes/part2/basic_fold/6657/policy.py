import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · unfold the cloth
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · adjust the cloth
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · lift and spread the cloth
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 4 · fold the cloth lengthwise
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')

    # Phase 5 · fold the cloth again
    unresolved('other', 'cloth', 'none', 'The named object has no unique matching mask track.')


perform()
