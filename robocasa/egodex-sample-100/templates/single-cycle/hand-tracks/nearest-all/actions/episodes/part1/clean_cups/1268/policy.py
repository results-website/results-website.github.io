import numpy as np


def unresolved(goal, item, target, reason):
    raise RuntimeError(f'{goal} on {item} toward {target}: {reason}')


def perform():

    # Phase 1 · rotating yellow cup while holding blue cup inside
    unresolved('other', 'cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 2 · lifting yellow cup slightly while holding blue cup inside
    unresolved('other', 'cup', 'none', 'The named object has no unique matching mask track.')

    # Phase 3 · rotating yellow cup while holding blue cup inside
    unresolved('other', 'cup', 'none', 'The named object has no unique matching mask track.')


perform()
